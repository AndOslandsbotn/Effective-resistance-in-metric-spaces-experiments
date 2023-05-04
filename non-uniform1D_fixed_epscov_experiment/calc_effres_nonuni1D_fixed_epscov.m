clear all;
close all;
clc;
rng(3);

tag = '_fixed_epscov_density_scaling';

%num_samples = [10000, 20000, 30000, 40000, 50000, 60000];
num_samples = [1000, 5000, 10000, 20000, 40000];
level = 7;
source_radius = 0.1;
kernel_bandwidth = 0.1;
idx_source = 1;

%%
point1 = 0.1;
point2 = 0.2;
point3 = 0.5;
point4 = 0.8;
point5 = 0.9;
points = [point1; point2; point3; point4; point5];

%%
save_metadata(source_radius, kernel_bandwidth)

num_iter = length(num_samples);
num_points = length(points);

d_arrays = zeros(num_points, num_iter);
ds_arrays = zeros(num_points, num_iter);

er_arrays = zeros(num_points-1, num_iter);
ers_arrays = zeros(num_points-1, num_iter);
indices_array = cell(5,1);

num_centers_grid = zeros(1, num_iter);
for i = 1:num_iter
    tic
    sample_size = num_samples(i);
    
    data = load(append('Data/nonuniform1D', '_lvl', num2str(level), '_n', num2str(sample_size), '.mat'));
    centers = data.centers;
    densities = data.densities;
    indices = data.indices;
    num_centers_grid(i) = length(centers);
    
    special_points = zeros(1, num_points);
    for idx = 1:length(points)
        special_points(idx) = centers(idx, :);
    end
    
    % In case epsilon cover has not properly estimated densities
    num_corrected_densities = 0;
    for j = 1:length(densities)
       if densities(j) == 0
          num_corrected_densities = num_corrected_densities + 1;
          densities(j) = 1/num_centers_grid(i);
       end
    end
    disp("num_corrected_densities")
    disp(num_corrected_densities)
    
    if strcmp(tag, '_uniform_scaling')
       densities = 1/num_centers_grid(i)*ones(1, length(densities)); 
    end
	[L, W] = laplacian(centers, densities, kernel_bandwidth);
    
	% Get degrees of nodes
	d = sum(W, 2);
    for idx = 1:length(points)
        d_arrays(idx, i) = d(idx);
    end
    
    % Calc ER
    for idx=2:length(points)
        er_arrays(idx-1, i) = calc_effective_resistance(L, idx_source, idx);
    end
    
    % Calc ER between sets
    for idx=1:length(points)
        indices = find_indices(centers, centers(idx, :), source_radius);
        indices_array{idx} = indices{1};
    end
    
    for idx=1:length(points)
        ds = sum(L(indices_array{idx}, indices_array{idx}), 'all');
        ds_arrays(idx, i) = ds;
    end
    
    for idx=2:length(points)
        ers_arrays(idx-1, i) = calc_effective_resistance(L, indices_array{idx_source}, indices_array{idx});
    end
    toc
end


csvwrite(append('Results', '/inquiery_points', '.txt'), points);
csvwrite(append('Results', '/num_centers_grid', tag, '.txt'), num_centers_grid);
csvwrite(append('Results', '/num_samples_grid', tag, '.txt'), num_samples);

csvwrite(append('Results', '/er', tag, '.txt'), er_arrays);
csvwrite(append('Results', '/ers', tag, '.txt'), ers_arrays);

csvwrite(append('Results', '/node_degrees', tag, '.txt'), d_arrays);
csvwrite(append('Results', '/node_degrees_set', tag, '.txt'), ds_arrays);   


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
    commaHeader = [cHeader;repmat({','}, 1, numel(cHeader))]; %insert commaas
    commaHeader = commaHeader(:)';
    textHeader = cell2mat(commaHeader); %cHeader in text with commas

    fid = fopen(append('Results/', 'metadata', '.txt'),'w'); 
    fprintf(fid,'%s\n', textHeader);
    fclose(fid);
    dlmwrite(append('Results/', 'metadata', '.txt'), metadata, '-append');
end




