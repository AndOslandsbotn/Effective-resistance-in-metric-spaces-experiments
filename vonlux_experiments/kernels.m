classdef kernels
   methods(Static)
       
    function W = construct_weight_matrix(X, idx)
        [n, ~] = size(X);
        W = zeros(n, n);
        for i=1:length(idx)
            W(i, idx{i}) = 1;
            W(idx{i}, i) = 1; % To ensure symmetry when using indices from knn graph
        end   
    end

    function W = radial_kernel(obj, X, radius)
        idx = rangesearch(X, X, radius, 'Distance', 'euclidean');
        W = obj.construct_weight_matrix(X, idx);
    end

    function [W, max_nn_dist] = knn_kernel(kernelsObj, X, k)     
        [n, ~] = size(X);
        [idx, D] = knnsearch(X, X, 'K', k, 'Distance', 'euclidean');
        idx = mat2cell(idx, ones(n, 1));
        max_nn_dist = max(D, [], 'all');
        W = kernelsObj.construct_weight_matrix(X, idx);
    end

    function W = gaussian_kernel(X, bandwidth)
        nsq = sum(X.^2, 2);
        K = bsxfun(@minus,nsq,(2*X)*X.');
        K = bsxfun(@plus,nsq.',K);
        W = exp(-K./bandwidth^2);
    end
   end
end

