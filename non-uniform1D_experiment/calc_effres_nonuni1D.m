clear all;
close all;
clc;
rng(3);

source_radius = 0.1;
kernel_bandwidth = 0.1;
idx_source = 1;

tag = '_no_epscov';
     
%%
point1 = 0.1;
point2 = 0.2;
point3 = 0.5;
point4 = 0.8;
point5 = 0.9;
points = [point1; point2; point3; point4; point5];

%num_samples_grid = [500, 600, 1200, 4000, 10000, 20000]; %, 22427];
num_samples_grid = [500, 600, 1000, 4000, 10000, 20000]; %, 22427];

save_metadata(source_radius, kernel_bandwidth);

d_arrays = zeros(length(points), length(num_samples_grid));
ds_arrays = zeros(length(points), length(num_samples_grid));
er_arrays = zeros(length(points)-1, length(num_samples_grid));
ers_arrays = zeros(length(points)-1, length(num_samples_grid));
time_logg = zeros(length(num_samples_grid), 1);
 
indices_array = cell(5,1);
for i = 1:length(num_samples_grid)

    N = num_samples_grid(i);
    
    data = load(append('Data/nonuniform1D', '.mat'));
    X = data.data';
    indices = randsample(length(X), N);
    X = X(indices);
    
    X = [points; X];
    
    densities = 1/num_samples_grid(i)*ones(1, length(X)); 
	[L, W] = laplacian(X, densities, kernel_bandwidth);
    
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
        ds_arrays(idx, i) = ds;
    end
    
    avg_ers_exc_time = 0;
    for idx=2:length(points)
        tStart = cputime;
        ers_arrays(idx-1, i) = calc_effective_resistance(L, indices_array{idx_source}, indices_array{idx});
        exc_time = cputime - tStart
    avg_ers_exc_time = avg_ers_exc_time + exc_time;
    end
    time_logg(i) = avg_ers_exc_time/length(points);

    
end
csvwrite(append('Results', '/time_logg', '.txt'), time_logg);
csvwrite(append('Results', '/inquiery_points', '.txt'), points);
csvwrite(append('Results', '/num_samples_grid', tag, '.txt'), num_samples_grid);

csvwrite(append('Results', '/er', tag, '.txt'), er_arrays);
csvwrite(append('Results', '/ers', tag, '.txt'), ers_arrays);

csvwrite(append('Results', '/node_degrees', tag, '.txt'), d_arrays);
csvwrite(append('Results', '/node_degrees_set', tag, '.txt'), ds_arrays);   



%% Functions
function idx = find_indices(X, points, radius)
    idx = rangesearch(X, points, radius, 'Distance', 'euclidean');
end

function idx = radial_kernel(X, radius)
    idx = rangesearch(X, X, radius, 'Distance', 'euclidean');
end

function [L, W] = laplacian(X, density, kernel_param)
    idx = radial_kernel(X, kernel_param);
    
    W = construct_weight_matrix(X, density, idx);
    
    %if strcmp(tag, '_scaling')
    %    [n, ~] = size(X);
    %    W = W./n^2; 
    %end
    D = sum(W, 2);
    L = diag(D) - W;
    L = sparse(L); 
end

function W = construct_weight_matrix(X, density, idx)
    [n, ~] = size(X);
    W = zeros(n, n);
    for i=1:length(idx)
        W(i, idx{i}) = density(i).*density(idx{i});
        %W(idx{i}, i) = 1./density(i).*density(idx{i}); % To ensure symmetry when using indices from knn graph
    end   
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

function save_metadata(source_radius, kernel_bandwidth)
    metadata = [source_radius, kernel_bandwidth];
    cHeader = {'source_radius' 'kernel_bandwidth'}; %dummy header
    commaHeader = [cHeader;repmat({','},1,numel(cHeader))]; %insert commaas
    commaHeader = commaHeader(:)';
    textHeader = cell2mat(commaHeader); %cHeader in text with commas

    fid = fopen(append('Results', '/metadata', '.txt'),'w'); 
    fprintf(fid,'%s\n', textHeader);
    fclose(fid);
    dlmwrite(append('Results', '/metadata', '.txt'), metadata, '-append');
end






