clear all;
close all;
clc;
rng(10)

source_radius = 0.05;
kernel_bandwidth = 0.08; 
factor=2;
%tag = '_no_scaling';
tag = '_scaling';

num_samples_background = 10000; % 3000
num_samples_grid = [100, 200, 500, 1000, 2000, 4000, 6000, 8000, 12000, 16000];
grid_size = length(num_samples_grid);

save_metadata(source_radius, kernel_bandwidth, factor)

d_i_array = zeros(1, grid_size);
d_j_array = zeros(1, grid_size);
d_k_array = zeros(1, grid_size);
d_p_array = zeros(1, grid_size);

ds_i_array = zeros(1, grid_size);
ds_j_array = zeros(1, grid_size);
ds_k_array = zeros(1, grid_size);
ds_p_array = zeros(1, grid_size);

er_ij_array = zeros(1, grid_size);
er_ik_array = zeros(1, grid_size);
er_ip_array = zeros(1, grid_size);

ers_ij_array = zeros(1, grid_size);
ers_ik_array = zeros(1, grid_size);
ers_ip_array = zeros(1, grid_size);

idx_i = 1; 
idx_j = 2;
idx_k = 3;
idx_p = 4;

halfmoon_with_background=load(append('Data/halfmoon_data_factor', num2str(factor), '.mat'));
x_i = halfmoon_with_background.x_i;
x_j = halfmoon_with_background.x_j;
x_k = halfmoon_with_background.x_k;
x_p = halfmoon_with_background.x_p;
halfmoonData = halfmoon_with_background.halfmoon;
backgroundData = halfmoon_with_background.background;

indices = randsample(length(backgroundData), num_samples_background);
backgroundData = backgroundData(indices, :);

for i = 1:length(num_samples_grid)
    tic
    num_samples = num_samples_grid(i);
    
    indices = randsample(length(halfmoonData), num_samples);
    
    halfmoon = halfmoonData(indices, :);
    halfmoon = cat(1, x_p, halfmoon);
    halfmoon = cat(1, x_k, halfmoon);
    halfmoon = cat(1, x_j, halfmoon);
    halfmoon = cat(1, x_i, halfmoon);
    halfmoon_w_background = cat(1, halfmoon, backgroundData);
    
	[L, W] = laplacian(halfmoon_w_background, kernel_bandwidth, tag);

	% Get degrees of nodes
	d = sum(W, 2);
	d_i_array(i) = d(idx_i);
	d_j_array(i) = d(idx_j);
    d_k_array(i) = d(idx_k);
    d_p_array(i) = d(idx_p);
        
	% Calc normal effective resistance
	rij = calc_effective_resistance(L, idx_i, idx_j);
    rik = calc_effective_resistance(L, idx_i, idx_k);
    rip = calc_effective_resistance(L, idx_i, idx_p);

	er_ij_array(i) = rij;
    er_ik_array(i) = rik;
    er_ip_array(i) = rip;
    
	% Calc effective resistance between sets. NB! we only find indices from
    % the half moon.
	indices_i = find_indices(halfmoon, x_i, source_radius);
	indices_i = indices_i{1};
    
	indices_j = find_indices(halfmoon, x_j, source_radius);
	indices_j = indices_j{1};
    
    indices_k = find_indices(halfmoon, x_k, source_radius);
	indices_k = indices_k{1};
    
    indices_p = find_indices(halfmoon, x_p, source_radius);
	indices_p = indices_p{1};


	% Get degrees of region nodes
	%ds_i_array(i) = sum(d(indices_i));
	%ds_j_array(i) = sum(d(indices_j));
	%ds_k_array(i) = sum(d(indices_k));
    
    ds_i_array(i) = sum(L(indices_i, indices_i), 'all');
    ds_j_array(i) = sum(L(indices_j, indices_j), 'all');
    ds_k_array(i) = sum(L(indices_k, indices_k), 'all');
    ds_p_array(i) = sum(L(indices_p, indices_p), 'all');
    
	rij = calc_effective_resistance(L, indices_i, indices_j);
	rik = calc_effective_resistance(L, indices_i, indices_k);
   	rip = calc_effective_resistance(L, indices_i, indices_p);
	
	ers_ij_array(i) = rij;
	ers_ik_array(i) = rik;
    ers_ip_array(i) = rip;
    toc
end

% Save data
inquiery_points = [x_i, x_j, x_k, x_p];
csvwrite(append('Results', '/inquiery_points_factor', num2str(factor), '.txt'), inquiery_points);

csvwrite(append('Results', '/num_samples_grid_factor', num2str(factor), tag, '.txt'), num_samples_grid);

results_er = [er_ij_array; er_ik_array; er_ip_array];
results_ers = [ers_ij_array; ers_ik_array; ers_ip_array];
csvwrite(append('Results', '/er_factor', num2str(factor), tag, '.txt'), results_er);
csvwrite(append('Results', '/ers_factor', num2str(factor), tag, '.txt'), results_ers);

node_degrees = [d_i_array; d_j_array; d_k_array; d_p_array];
node_degrees_set = [ds_i_array; ds_j_array; ds_k_array; ds_p_array];
csvwrite(append('Results', '/node_degrees_factor', num2str(factor), tag, '.txt'), node_degrees);
csvwrite(append('Results', '/node_degrees_set_factor', num2str(factor), tag, '.txt'), node_degrees_set);

limit_er_ij = 1./d_i_array + 1./d_j_array;
limit_er_ik = 1./d_i_array + 1./d_k_array;
limit_er_ip = 1./d_i_array + 1./d_p_array;

limit_ers_ij = 1./ds_i_array + 1./ds_j_array;
limit_ers_ik = 1./ds_i_array + 1./ds_k_array;
limit_ers_ip = 1./ds_i_array + 1./ds_p_array;

rel_diff_er_and_lim_ij = abs(er_ij_array - limit_er_ij)./er_ij_array;
rel_diff_er_and_lim_ik = abs(er_ik_array - limit_er_ik)./er_ik_array;
rel_diff_er_and_lim_ip = abs(er_ip_array - limit_er_ip)./er_ip_array;

rel_diff_ers_and_lim_ij = abs(ers_ij_array - limit_ers_ij)./ers_ij_array;
rel_diff_ers_and_lim_ik = abs(ers_ik_array - limit_ers_ik)./ers_ik_array;
rel_diff_ers_and_lim_ip = abs(ers_ip_array - limit_ers_ip)./ers_ip_array;

% Distance ratios
er_ratio_ij_ip = er_ij_array./er_ip_array;
er_ratio_ik_ip = er_ik_array./er_ip_array;

ers_ratio_ij_ip = ers_ij_array./ers_ip_array;
ers_ratio_ik_ip = ers_ik_array./ers_ip_array;

% Von lux limit ratios
lim_er_ratio_ij_ip = limit_er_ij./limit_er_ip;
lim_er_ratio_ik_ip = limit_er_ik./limit_er_ip;

lim_ers_ratio_ij_ip = limit_ers_ij./limit_ers_ip;
lim_ers_ratio_ik_ip = limit_ers_ik./limit_ers_ip;

figure()
plot(num_samples_grid, rel_diff_er_and_lim_ij)
hold on
plot(num_samples_grid, rel_diff_er_and_lim_ik)
plot(num_samples_grid, rel_diff_er_and_lim_ip)

plot(num_samples_grid, rel_diff_ers_and_lim_ij)
plot(num_samples_grid, rel_diff_ers_and_lim_ik)
plot(num_samples_grid, rel_diff_ers_and_lim_ip)
set(gca, 'YScale', 'log')
legend('Rel ij',  'Rel ik', 'Rel ip', 'Rel set ij', 'Rel set ik', 'Rel set ip')

figure()
plot(num_samples_grid, er_ratio_ij_ip)
hold on
plot(num_samples_grid, er_ratio_ik_ip)
plot(num_samples_grid, lim_er_ratio_ij_ip)
plot(num_samples_grid, lim_er_ratio_ik_ip)
plot([num_samples_grid(1), num_samples_grid(end)],[0.5, 0.5])
plot([num_samples_grid(1), num_samples_grid(end)],[0.25, 0.25])
legend('R ratio ij/ip', 'R ratio ik/ip', ...
    'lim R ratio ij/ip', 'lim R ratio ik/ip', 'Expected ik/ip = 0.5', 'Expected ij/ip = 0.25')

figure()
plot(num_samples_grid, ers_ratio_ij_ip)
hold on
plot(num_samples_grid, ers_ratio_ik_ip)
plot(num_samples_grid, lim_ers_ratio_ij_ip)
plot(num_samples_grid, lim_ers_ratio_ik_ip)
plot([num_samples_grid(1), num_samples_grid(end)],[0.5, 0.5])
plot([num_samples_grid(1), num_samples_grid(end)],[0.25, 0.25])
legend('Rs ratio ij/ip', 'Rs ratio ik/ip', ...
    'lim Rs ratio ij/ip', 'lim Rs ratio ik/ip', 'Expected ik/ip = 0.5', 'Expected ij/ip = 0.25')

function idx = find_indices(X, points, radius)
    idx = rangesearch(X, points, radius, 'Distance', 'euclidean');
end

function W = radial_kernel(X, radius)
    idx = rangesearch(X, X, radius, 'Distance', 'euclidean');
    W = construct_weight_matrix(X, idx);
end

function [L, W] = laplacian(X, kernel_param, tag)
    W = radial_kernel(X, kernel_param);
    if strcmp(tag, '_scaling')
        [n, ~] = size(X);
        W = W./n^2; 
    end
    D = sum(W, 2);
    L = diag(D) - W;
    L = sparse(L); 
end

function W = construct_weight_matrix(X, idx)
    [n, ~] = size(X);
    W = zeros(n, n);
    for i=1:length(idx)
        W(i, idx{i}) = 1;
        W(idx{i}, i) = 1; % To ensure symmetry when using indices from knn graph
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


function save_metadata(source_radius, kernel_bandwidth, factor)
    metadata = [source_radius, kernel_bandwidth];
    cHeader = {'source_radius' 'kernel_bandwidth'}; %dummy header
    commaHeader = [cHeader;repmat({','}, 1, numel(cHeader))]; %insert commaas
    commaHeader = commaHeader(:)';
    textHeader = cell2mat(commaHeader); %cHeader in text with commas

    fid = fopen(append('Results', '/metadata_factor', num2str(factor), '.txt'),'w'); 
    fprintf(fid,'%s\n', textHeader);
    fclose(fid);
    dlmwrite(append('Results', '/metadata_factor', num2str(factor), '.txt'), metadata, '-append');
end