%data_type = 'uniform';
%data_type = 'usps';
%data_type = 'mnist';
%use_regions = true/false;
%num_samples = [1000, 3000]; %, 5000, 7000, 9000]; %, 10000];
function run_samples_experiments(data_type, use_regions, num_samples)
dim = 3;
loop_quantity = 'num_samples';

data_set_collection = cell(length(num_samples), 1);
knn_collection = zeros(length(num_samples), 1);
source_radius_collection = zeros(length(num_samples), 1);
test_sample_indices_collection = zeros(length(num_samples), 4);

X = [];
for i = 1:length(num_samples)
    N = num_samples(i);
    if strcmp(data_type, 'mnist')
        X = load_mnist_data(N);
    elseif strcmp(data_type, 'usps')
        % Here num_samples is number of samples per digit ...
        [X, ~, ~] = preprocess_usps_data2(N);
    elseif strcmp(data_type, 'uniform')
        X = generate_Ddim_data(N, X, dim);
    end
    data_set_collection{i} = X;
    knn_collection(i) = round(N/10);
    
    if strcmp(data_type, 'uniform')
        test_sample_indices_collection(i, :) = [1, 2, 3, 4]; %randsample(1:1:num_samples, num_test_samples);
    elseif strcmp(data_type, 'usps')
        rng(3)
        test_sample_indices_collection(i, :) = [1, 2*N+1, 3*N+1, 4*N+1];
    end
end

sr = estimate_source_radius(X, 20);
for i = 1:length(num_samples) 
    % we use the same source radius for all samples sizes. For larger
    % sample sizes, the number of samples inside the source is larger and
    % larger
    source_radius_collection(i) = sr;
end


tic
kernel_type = 'knn';
loopSamplesObj = loopData(kernel_type, test_sample_indices_collection, knn_collection, ...
    data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type);
loopSamplesObj = loopSamplesObj.loop();
max_nn_dist_collection = loopSamplesObj.max_nn_dist_collection;
radius_collection = max_nn_dist_collection;
toc

tic
kernel_type = 'radial';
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

function X = generate_Ddim_data(N, Xold, dim);
    rng(3)
    [Nold, ~] = size(Xold);
    if Nold == 0 % special points, choosen such that sources wont overlap, for which we will do comparisons
       point = 0.7*ones(1, dim);
       point(1) = 0.2;
       point(2) = 0.9;
       point(end) = 0.6;
       Xold = [0.2*ones(1, dim); 0.5*ones(1, dim); ...
           0.9*ones(1, dim); point];
    end
    [Nold, ~] = size(Xold);
    Xnew = rand(N-Nold, dim);
    X = [Xold; Xnew];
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

end