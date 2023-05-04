clear all;
close all;
clc;
mkdir 'Results' 
rng(3);

dsphere = 3;
dplane = 1;
tag = '_uniform_scaling';
%tag = '_density_scaling';

levels = [10, 11, 12, 13];
kernel_bandwidths = [0.4, 0.3, 0.3, 0.3];
source_radius = 0.15;

point_i = [0,0,0];
point_j = [-0.3, -0.3, -0.3];
point_k = [3,0,0];
%point_i = [0.9, 0, 0];
%point_j = [-0.4, -0.4, -0.4];
%dist_ij = norm(point_i-point_j, 2);
%point_k = zeros(1, 3);
%point_k(1) = point_i(1) + dist_ij;

num_lvls = length(levels);
save_metadata(source_radius, kernel_bandwidths)

d_i_array = zeros(1, num_lvls);
d_j_array = zeros(1, num_lvls);
d_k_array = zeros(1, num_lvls);
ds_i_array = zeros(1, num_lvls);
ds_j_array = zeros(1, num_lvls);
ds_k_array = zeros(1, num_lvls);

er_ij_array = zeros(1, num_lvls);
er_ik_array = zeros(1, num_lvls);
ers_ij_array = zeros(1, num_lvls);
ers_ik_array = zeros(1, num_lvls);

idx_i = 1; 
idx_j = 2;
idx_k = 3; 
num_samples_grid = zeros(1, num_lvls);
for i = 1:num_lvls
    kernel_bandwidth = kernel_bandwidths(i);
    tic
    lvl = levels(i);
    disp('lvl')
    disp(lvl)
    dumbbellData=load(append('Data/dumbbell_Dsphere', num2str(dsphere), ...
        '_Dplane', num2str(dplane), '_lvl', num2str(lvl), '.mat'));
    dumbbell = dumbbellData.centers;
    
    figure()
    title(append('lvl', num2str(lvl)))
    scatter3(dumbbell(:, 1), dumbbell(:, 2), dumbbell(:, 3))
    
    
    densities = dumbbellData.densities;
    num_samples_grid(i) = length(dumbbell);
    
    disp(length(dumbbell))
    
    source = dumbbell(idx_i, :);
    sink_j = dumbbell(idx_j, :);
    sink_k = dumbbell(idx_k, :);
    
    num_corrected_densities = 0;
    for j = 1:length(densities)
       if densities(j) == 0
           num_corrected_densities = num_corrected_densities + 1;
          % In case epsilon cover has not properly estimated densities
          densities(j) = 1/num_samples_grid(i);
       end
    end
    disp("num_corrected_densities")
    disp(num_corrected_densities)
    
    if strcmp(tag, '_uniform_scaling')
       densities = 1/num_samples_grid(i)*ones(1, length(densities)); 
    end
	[L, W] = laplacian(dumbbell, densities, kernel_bandwidth);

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
	indices_i = find_indices(dumbbell, source, source_radius);
	indices_i = indices_i{1};
    
	indices_j = find_indices(dumbbell, sink_j, source_radius);
	indices_j = indices_j{1};
    
	indices_k = find_indices(dumbbell, sink_k, source_radius);
	indices_k = indices_k{1};

	% Get degrees of region nodes
    ds_i_array(i) = sum(L(indices_i, indices_i), 'all');
    ds_j_array(i) = sum(L(indices_j, indices_j), 'all');
    ds_k_array(i) = sum(L(indices_k, indices_k), 'all');

	rij = calc_effective_resistance(L, indices_i, indices_j);
	rik = calc_effective_resistance(L, indices_i, indices_k);
	toc
	ers_ij_array(i) = rij;
	ers_ik_array(i) = rik;
end

% Save data
inquiery_points = [source; sink_j; sink_k];
csvwrite(append('Results', '/inquiery_points', '.txt'), inquiery_points);
csvwrite(append('Results', '/num_samples_grid', tag, '.txt'), num_samples_grid);

results_er = [er_ij_array; er_ik_array];
csvwrite(append('Results', '/er', tag, '.txt'), results_er);

results_ers = [ers_ij_array; ers_ik_array];
csvwrite(append('Results',  '/ers', tag, '.txt'), results_ers);

node_degrees = [d_i_array; d_j_array; d_k_array];
node_degrees_set = [ds_i_array; ds_j_array; ds_k_array];
csvwrite(append('Results', '/node_degrees', tag, '.txt'), node_degrees);
csvwrite(append('Results', '/node_degrees_set', tag, '.txt'), node_degrees_set);

limit_er_ij = 1./d_i_array + 1./d_j_array;
limit_er_ik = 1./d_i_array + 1./d_k_array;
limit_ers_ij = 1./ds_i_array + 1./ds_j_array;
limit_ers_ik = 1./ds_i_array + 1./ds_k_array;

rel_diff_er_and_lim_ij = (er_ij_array - limit_er_ij)./er_ij_array;
rel_diff_er_and_lim_ik = (er_ij_array - limit_er_ik)./er_ik_array;
rel_diff_ers_and_lim_ij = (ers_ij_array - limit_ers_ij)./ers_ij_array;
rel_diff_ers_and_lim_ik = (ers_ij_array - limit_ers_ik)./ers_ik_array;

er_ratio = er_ij_array./er_ik_array;
ers_ratio = ers_ij_array./ers_ik_array;

figure()
plot(num_samples_grid, rel_diff_er_and_lim_ij)
hold on
plot(num_samples_grid, rel_diff_er_and_lim_ik)
plot(num_samples_grid, rel_diff_ers_and_lim_ij)
plot(num_samples_grid, rel_diff_ers_and_lim_ik)
legend('Rel ij', 'Rel ik', 'Rel set ij', 'Rel set ik')

figure()
plot(num_samples_grid, er_ratio)
hold on
plot(num_samples_grid, ers_ratio)
legend('R ratio', 'RS ratio')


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

    fid = fopen(append('Results', '/metadata', '.txt'),'w'); 
    fprintf(fid,'%s\n', textHeader);
    fclose(fid);
    dlmwrite(append('Results', '/metadata', '.txt'), metadata, '-append');
end