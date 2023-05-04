clear all;
close all;
clc;
rng(3);
mkdir 'Results' 'dim2'
mkdir 'Results' 'dim3'

dim = 3;
source_radius = 0.1;
kernel_bandwidth = 0.2;
omega = 12; 
tag = '_no_scaling';
%tag = '_scaling';
idx_source = 1;
        
if dim == 2;
    point1 = 0.2;
    point2 = 0.4;
    point3 = 0.6;
    point4 = 0.7;
    point5 = 0.8;
elseif dim == 3;
    point1 = [0.2, 0.2];
    point2 = [0.4, 0.4];
    point3 = [0.6, 0.6];
    point4 = [0.7, 0.7];
    point5 = [0.8, 0.8];
end
points = [point1; point2; point3; point4; point5];

if dim == 2;
    num_samples_grid = [300, 400, 600, 800, 1000, 2000, 3000, 4000, 5000, 10000, 20000, 30000];
elseif dim == 3;
    num_samples_grid = [1000, 2000, 3000, 4000, 5000, 10000, 20000, 40000, 60000];
end
    
save_metadata(source_radius, kernel_bandwidth, dim);

d_arrays = zeros(length(points), length(num_samples_grid));
ds_arrays = zeros(length(points), length(num_samples_grid));
er_arrays = zeros(length(points)-1, length(num_samples_grid));
ers_arrays = zeros(length(points)-1, length(num_samples_grid));

indices_array = cell(5,1);

for i = 1:length(num_samples_grid)
    tic
    N = num_samples_grid(i);
    if dim == 2;
        xcoord = generate_1D_data_include(points, N);
    elseif dim == 3;
        xcoord = generate_2D_data_include(points, N);
    end
    [X, xcoord] = generate_swissroll(xcoord, omega, dim);
    [L, W] = laplacian(X, kernel_bandwidth, N, tag);
    
    % Get node degrees
    d = sum(W, 2);
    d_arrays(:, i) = d(1:length(points));
    
    % Calc normal effective resistance
    for idx=2:length(points)
        er_arrays(idx-1, i) = calc_effective_resistance(L, idx_source, idx);
    end
    
    for idx=1:length(points)
        indices = find_indices(X, X(idx, :), source_radius);
        indices_array{idx} = indices{1};
    end
    
    % Degrees of region nodes
    for idx=1:length(points)
        ds = sum(L(indices_array{idx}, indices_array{idx}), 'all');
        ds_arrays(:, idx) = d(1:length(points));
    end
    
    for idx=2:length(points)
        ers_arrays(idx-1, i) = calc_effective_resistance(L, indices_array{idx_source}, indices_array{idx});
    end
    
    toc
end

csvwrite(append('Results', '/dim', num2str(dim), '/inquiery_points', '.txt'), points);
csvwrite(append('Results', '/dim', num2str(dim), '/num_samples_grid', tag, '.txt'), num_samples_grid);

csvwrite(append('Results', '/dim', num2str(dim), '/er', tag, '.txt'), er_arrays);
csvwrite(append('Results', '/dim', num2str(dim), '/ers', tag, '.txt'), ers_arrays);

csvwrite(append('Results', '/dim', num2str(dim), '/node_degrees', tag, '.txt'), d_arrays);
csvwrite(append('Results', '/dim', num2str(dim), '/node_degrees_set', tag, '.txt'), ds_arrays);   






%% Functions

function X = generate_1D_data_include(Xold, N)
    rng(1);
    [Nold, ~] = size(Xold);
    Xnew = rand(N-Nold, 1);
    X = [Xold;Xnew];
end

function X = generate_2D_data_include(Xold, N);
    rng(3)
    [Nold, ~] = size(Xold);
    Xnew = rand(N-Nold, 2);
    X = [Xold; Xnew];
end


function [swissRoll, xcoord] = generate_swissroll(X, omega, dim)
    if dim == 2;
        [swissRoll, xcoord] = generate_swissroll2D(X, omega);
    elseif dim == 3;
        [swissRoll, xcoord] = generate_swissroll3D(X, omega);
    end
    
    function [swissRoll, xcoord] = generate_swissroll2D(X, omega)
        swissRoll = [X.*cos(omega.*X), X.*sin(omega.*X)];
        xcoord = X;
    end
    function [swissRoll, xcoord] = generate_swissroll3D(X, omega)
        swissRoll = [X(:, 1).*cos(omega.*X(:, 1)), X(:, 2), X(:, 1).*sin(omega.*X(:, 1))];
        xcoord = X;
    end
end


function idx = find_indices(X, points, radius)
    idx = rangesearch(X, points, radius, 'Distance', 'euclidean');
end

function [L, W] = laplacian(X, kernel_param, N, tag)
    W = radial_kernel(X, kernel_param);
    if strcmp(tag, '_scaling')
        [n, ~] = size(X);
        W = W./n^2; 
    end
    D = sum(W, 2);
    L = diag(D) - W;
    L = sparse(L); 
end

function S = schur_comp(M, indices)
    [~, n] = size(M);
    indices_comp = setdiff(1:n, indices);
    A = M(indices, indices);
    B = M(indices, indices_comp);
    C = M(indices_comp, indices);
    D = M(indices_comp, indices_comp);
    
    DC = D\C;
    S = A - B * DC;
end

function [rij] = calc_effective_resistance(L, indices_source, indices_sink)
    indices = [indices_source, indices_sink];
    S = schur_comp(L, indices);
    [n, ~] = size(S);
    [~, m] = size(indices_source);
    ei = zeros(n, 1);
    ei(1:m) = 1;
    rij = 1/(transpose(ei)*S*ei);
end

function W = radial_kernel(X, radius)
    idx = rangesearch(X, X, radius, 'Distance', 'euclidean');
    W = construct_weight_matrix(X, idx);
end

function W = construct_weight_matrix(X, idx)
    [n, ~] = size(X);
    W = zeros(n, n);
    for i=1:length(idx)
        W(i, idx{i}) = 1;
        W(idx{i}, i) = 1; % To ensure symmetry when using indices from knn graph
    end   
end

function save_metadata(source_radius, kernel_bandwidth, dim)
    metadata = [source_radius, kernel_bandwidth];
    cHeader = {'source_radius' 'kernel_bandwidth'}; %dummy header
    commaHeader = [cHeader;repmat({','},1,numel(cHeader))]; %insert commaas
    commaHeader = commaHeader(:)';
    textHeader = cell2mat(commaHeader); %cHeader in text with commas

    fid = fopen(append('Results', '/dim', num2str(dim), '/metadata', '.txt'),'w'); 
    fprintf(fid,'%s\n', textHeader);
    fclose(fid);
    dlmwrite(append('Results', '/dim', num2str(dim), '/metadata', '.txt'), metadata, '-append');
end






