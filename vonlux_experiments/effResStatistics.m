classdef effResStatistics
   properties
        use_regions
        source_radius
        kernel_type %{mustBeText}
        kernel_param %{mustBeNumeric}
        test_sample_indices
        erObj
        X
   end
   
   methods
        function obj = effResStatistics(kernel_type, kernel_param, test_sample_indices, X, use_regions, source_radius)
            if nargin > 0
                obj.use_regions = use_regions;
                obj.source_radius = source_radius;
                obj.kernel_type = kernel_type;
                obj.X = X;
                obj.kernel_param = kernel_param;
                obj.test_sample_indices = test_sample_indices;
                obj.erObj = effRes(kernel_type, kernel_param, X, use_regions);
            end
        end 
       
       function node_pair_indices = create_node_pairs(obj)
           node_pair_indices = combvec(obj.test_sample_indices, obj.test_sample_indices)';
           node_pair_indices = node_pair_indices(node_pair_indices(:,1)~=node_pair_indices(:,2), :);
       end 
       
       function indices = find_regions(obj, idx)
            indices = rangesearch(obj.X, obj.X(idx, :), obj.source_radius, 'Distance', 'euclidean');
            indices = [indices{1}];
       end
       
       function reldev = gather_statistics(obj)
            node_pair_indices = obj.create_node_pairs();
            reldev = zeros(1, length(node_pair_indices));
            for i = 1:length(node_pair_indices);
                node_pair = node_pair_indices(i, :);
                if obj.use_regions == 1
                    indices_i = obj.find_regions(node_pair(1));
                    indices_j = obj.find_regions(node_pair(2));
                else
                    indices_i = [node_pair(1)];
                    indices_j = [node_pair(2)];
                end
                di = obj.erObj.get_degree(indices_i);
                dj = obj.erObj.get_degree(indices_j);
                rij = obj.erObj.calc_er(indices_i, indices_j);
                
                lim_ij = 1/di + 1/dj;
                reldev(i) = abs(rij - lim_ij)/rij;
            end
            
            max_reldev = max(reldev);
            mean_reldev = mean(reldev);
            reldev = [max_reldev, mean_reldev];

       end
   end
end