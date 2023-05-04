%data_type = 'usps'
%use_regions = true/false
function run_density_experiment(data_type, use_regions)
num_test_samples = 4;
loop_quantity = 'graph_denisty';
%num_samples = 9000;
num_samples_per_digit = 1000;
knn_collection = round(logspace(0.79899, 3.3, 10));
data_set_collection = cell(length(knn_collection), 1);
source_radius_collection = zeros(length(knn_collection), 1);
test_sample_indices_collection = zeros(length(knn_collection), 4);

[X, ~, ~] = preprocess_usps_data2(num_samples_per_digit);
%X = load_usps_data(num_samples);
for i = 1:length(knn_collection)
    data_set_collection{i} = X;
    source_radius_collection(i) = estimate_source_radius(X, 100);
    
    if strcmp(data_type, 'uniform')
        test_sample_indices_collection(i) = randsample(1:1:num_samples, num_test_samples);
    elseif strcmp(data_type, 'usps')
        rng(3)
        test_sample_indices_collection(i, :) = [1, 2*num_samples_per_digit+1, ...
            3*num_samples_per_digit+1, 4*num_samples_per_digit+1];
    end
end



fprintf('Starting knn \n')
tic
kernel_type = 'knn';
loopSamplesObj = loopData(kernel_type, test_sample_indices_collection, knn_collection, ...
    data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type);
loopSamplesObj = loopSamplesObj.loop();
max_nn_dist_collection = loopSamplesObj.max_nn_dist_collection;
toc

fprintf('Starting radial \n')
tic
radius_collection = max_nn_dist_collection;
kernel_type = 'radial';
loopSamplesObj = loopData(kernel_type, test_sample_indices_collection, radius_collection, ...
    data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type);
loopSamplesObj = loopSamplesObj.loop();
toc

fprintf('Starting gauss \n')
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

function Xtrain = load_mnist_data(sample_size);
    mnist = load('Data/mnist_all.mat');
    
    Xtrain = double([mnist.train0; mnist.train1; mnist.train2; ...
        mnist.train3; mnist.train4; mnist.train5; ...
        mnist.train6; mnist.train7; mnist.train8; mnist.train9]);
    
    [n, d] = size(Xtrain);
    Xtrain = Xtrain(randperm(n), :);
    Xtrain = Xtrain(1:sample_size, :);
end

function X = load_usps_data(sample_size);
    usps = load('Data/usps_all.mat');
    data = usps.data;
    
   X = [data(:, :, 1)'; data(:, :, 2)'; data(:, :, 3)'; data(:, :, 4)'; data(:, :, 5)'; ...
       data(:, :, 6)'; data(:, :, 7)'; data(:, :, 8)'; data(:, :, 9)'];
   X = double(X);
   [n, d] = size(X);
   X = X(randperm(n), :);
   X = X(1:sample_size, :);
end

end