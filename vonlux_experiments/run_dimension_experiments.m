function run_dimension_experiments(data_type, use_regions, dimension_grid)

num_test_samples = 4;
loop_quantity = 'dimension';
num_samples = 2000;
data_set_collection = cell(length(dimension_grid), 1);
knn_collection = zeros(length(dimension_grid), 1);
source_radius_collection = zeros(length(dimension_grid), 1);
test_sample_indices_collection = zeros(length(num_samples), 4);

X = [];
for i = 1:length(dimension_grid)
    dim = dimension_grid(i);
    X = generate_Ddim_data(num_samples, dim);
    data_set_collection{i} = X;
    knn_collection(i) = 100;
    test_sample_indices_collection(i, :) = [1, 2, 3, 4];
end
%test_sample_indices = randsample(1:1:num_samples, num_test_samples);


for i = 1:length(dimension_grid) 
    source_radius_collection(i) = estimate_source_radius(data_set_collection{i}, 5);
end


tic
kernel_type = 'knn';
loopSamplesObj = loopData(kernel_type, test_sample_indices_collection, knn_collection, ...
    data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type);
loopSamplesObj = loopSamplesObj.loop();
max_nn_dist_collection = loopSamplesObj.max_nn_dist_collection;
toc

tic
kernel_type = 'radial';
radius_collection = max_nn_dist_collection;
loopSamplesObj = loopData(kernel_type, test_sample_indices_collection, radius_collection, ...
    data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type);
loopSamplesObj = loopSamplesObj.loop();
toc

tic
kernel_type = 'gauss';
bandwidth_collection = max_nn_dist_collection;
loopSamplesObj = loopData(kernel_type, test_sample_indices_collection, bandwidth_collection, ...
    data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type);
loopSamplesObj = loopSamplesObj.loop();
toc

function source_radius = estimate_source_radius(X, k);
    [idx, D] = knnsearch(X, X, 'K', k, 'Distance', 'euclidean');
    source_radius = max(D, [], 'all');
end

%function X = generate_Ddim_data(N, dim);
%    rng(3)
%    X = rand(N, dim);
%end

function X = generate_Ddim_data(N, dim);
    rng(3)
  
    point = 0.7*ones(1, dim);
    point(1) = 0.2;
    point(2) = 0.9;
    point(end) = 0.6;
    Xspecial = [0.2*ones(1, dim); 0.5*ones(1, dim); ...
           0.9*ones(1, dim); point];

    [Nspecial, ~] = size(Xspecial);
    Xnew = rand(N-Nspecial, dim);
    X = [Xspecial; Xnew];
end



end