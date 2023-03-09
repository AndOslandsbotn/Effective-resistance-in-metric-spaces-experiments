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
%tag = '_no_scaling';
tag = '_scaling';
if dim == 2;
    point_i = 0.2;
    point_j = 0.6;
    point_k = 0.8;
elseif dim == 3;
    point_i = [0.2, 0.2];
    point_j = [0.6, 0.2];
    point_k = [0.8, 0.2];
end
if dim == 2;
    num_samples_grid = [300, 400, 600, 800, 1000, 2000, 3000, 4000, 5000, 10000, 20000, 30000];
elseif dim == 3;
    num_samples_grid = [1000, 2000, 3000, 4000, 5000, 10000, 20000, 40000, 60000];
end
    
save_metadata(source_radius, kernel_bandwidth, dim);

d_i_array = zeros(1, length(num_samples_grid)); % These are the node degrees
d_j_array = zeros(1, length(num_samples_grid));
d_k_array = zeros(1, length(num_samples_grid));
ds_i_array = zeros(1, length(num_samples_grid));
ds_j_array = zeros(1, length(num_samples_grid));
ds_k_array = zeros(1, length(num_samples_grid));

er_ij_array = zeros(1, length(num_samples_grid));
er_ik_array = zeros(1, length(num_samples_grid));
ers_ij_array = zeros(1, length(num_samples_grid));
ers_ik_array = zeros(1, length(num_samples_grid));

xcoord = [point_i; point_j; point_k];
idx_i = 1; 
idx_j = 2;
idx_k = 3; 
for i = 1:length(num_samples_grid)
    tic
    N = num_samples_grid(i);
    if dim == 2;
        xcoord = generate_1D_data_include(xcoord, N);
    elseif dim == 3;
        xcoord = generate_2D_data_include(xcoord, N);
    end
    [X, xcoord] = generate_swissroll(xcoord, omega, dim);
    source = X(idx_i, :);
    sink_j = X(idx_j, :);
    sink_k = X(idx_k, :);

    [L, W] = laplacian(X, kernel_bandwidth, N, tag);

    % Get degrees of nodes
    d = sum(W, 2);
    d_i_array(i) = d(idx_i);
    d_j_array(i) = d(idx_j);
    d_k_array(i) = d(idx_k);

    % Calc normal effective resistance
    rij = calc_effective_resistance(L, idx_i, idx_j);
    rik = calc_effective_resistance(L, idx_i, idx_k);

    er_ij_array(i) = rij;
    er_ik_array(i) = rik;

    % Calc effective resistance between sets
    indices_i = find_indices(X, source, source_radius);
    indices_i = indices_i{1};

    indices_j = find_indices(X, sink_j, source_radius);
    indices_j = indices_j{1};

    indices_k = find_indices(X, sink_k, source_radius);
    indices_k = indices_k{1};

    % Get degrees of region nodes
    %ds_i_array(i) = sum(d(indices_i));
    %ds_j_array(i) = sum(d(indices_j));
    %ds_k_array(i) = sum(d(indices_k));
    
    ds_i_array(i) = sum(L(indices_i, indices_i), 'all');
    ds_j_array(i) = sum(L(indices_j, indices_j), 'all');
    ds_k_array(i) = sum(L(indices_k, indices_k), 'all');

    rij = calc_effective_resistance(L, indices_i, indices_j);
    rik = calc_effective_resistance(L, indices_i, indices_k);
    toc
    ers_ij_array(i) = rij;
    ers_ik_array(i) = rik;
end

limit_er_ij = 1./d_i_array + 1./d_j_array;
limit_er_ik = 1./d_i_array + 1./d_k_array;
limit_ers_ij = 1./ds_i_array + 1./ds_j_array;
limit_ers_ik = 1./ds_i_array + 1./ds_k_array;

diff_er_jk = er_ik_array - er_ij_array;
diff_ers_jk = ers_ik_array - ers_ij_array;

rel_diff_er = diff_er_jk/er_ij_array(end);
rel_diff_ers = diff_ers_jk/ers_ij_array(end);

diff_er_and_lim_ij = er_ij_array - limit_er_ij;
diff_ers_and_lim_ij = ers_ij_array - limit_ers_ij;

inquiery_points = [point_i; point_j; point_k];
csvwrite(append('Results', '/dim', num2str(dim), '/inquiery_points', '.txt'), inquiery_points);
csvwrite(append('Results', '/dim', num2str(dim), '/num_samples_grid', tag, '.txt'), num_samples_grid);

results_er = [er_ij_array; er_ik_array];
csvwrite(append('Results', '/dim', num2str(dim), '/er', tag, '.txt'), results_er);

results_ers = [ers_ij_array; ers_ik_array];
csvwrite(append('Results', '/dim', num2str(dim), '/ers', tag, '.txt'), results_ers);

node_degrees = [d_i_array; d_j_array; d_k_array];
node_degrees_set = [ds_i_array; ds_j_array; ds_k_array];
csvwrite(append('Results', '/dim', num2str(dim), '/node_degrees', tag, '.txt'), node_degrees);
csvwrite(append('Results', '/dim', num2str(dim), '/node_degrees_set', tag, '.txt'), node_degrees_set);   


% Functions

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