classdef loopData
    properties
        data_type
        loop_quantity
        use_regions
        source_radius_collection
        data_set_collection
        kernel_type
        kernel_param_collection
        test_sample_indices_collection
        max_nn_dist_collection
    end
    methods
        function obj = loopData(kernel_type, test_sample_indices_collection, kernel_param_collection, data_set_collection, use_regions, source_radius_collection, loop_quantity, data_type)
            if nargin > 0
                obj.data_type = data_type;
                obj.loop_quantity = loop_quantity;
                obj.use_regions = use_regions;
                obj.source_radius_collection = source_radius_collection;
                obj.data_set_collection = data_set_collection;
                obj.kernel_type = kernel_type;
                obj.kernel_param_collection = kernel_param_collection;
                obj.test_sample_indices_collection = test_sample_indices_collection;
                obj.max_nn_dist_collection = zeros(length(obj.kernel_param_collection), 1);
            end
        end
        
       function obj = loop(obj)
            reldev = zeros(3, length(obj.data_set_collection));
            reldev_pos1 = zeros(1, length(obj.data_set_collection));
            reldev_pos2 = zeros(1, length(obj.data_set_collection));
            reldev_pos3 = zeros(1, length(obj.data_set_collection));

            obj_data_set_collection = obj.data_set_collection;
            obj_kernel_param_collection = obj.kernel_param_collection;
            obj_source_radius_collection = obj.source_radius_collection;
            obj_kernel_type = obj.kernel_type;
            obj_test_sample_indices_collection = obj.test_sample_indices_collection;
            obj_use_regions = obj.use_regions;
            obj_loop_quantity = obj.loop_quantity;
            obj_max_nn_dist_collection = zeros(length(obj.kernel_param_collection), 1);

            for i = 1:length(obj_data_set_collection)
                X = obj_data_set_collection{i};
                kernel_param = obj_kernel_param_collection(i);
                source_radius = obj_source_radius_collection(i);
                test_sample_indices = obj_test_sample_indices_collection(i, :);
                erstatObj = effResStatistics(obj_kernel_type, kernel_param, test_sample_indices, X, obj_use_regions, source_radius);
                if strcmp(obj_kernel_type, 'knn')
                    obj_max_nn_dist_collection(i) = erstatObj.erObj.max_nn_dist;
                end
                reldev_ = erstatObj.gather_statistics();
                
                [n, dim] = size(X);
                if strcmp(obj_loop_quantity, 'dimension')
                    reldev_pos1(i) = dim;
 
                elseif strcmp(obj_loop_quantity, 'num_samples')
                    reldev_pos1(i) = n;

                elseif strcmp(obj_loop_quantity, 'graph_denisty')
                    reldev_pos1(i) = kernel_param;
                end
                reldev_pos2(i) = reldev_(1);
                reldev_pos3(i) = reldev_(2);
            end

            reldev(1, :) = reldev_pos1;
            reldev(2, :) = reldev_pos2;
            reldev(3, :) = reldev_pos3;

            obj.max_nn_dist_collection = obj_max_nn_dist_collection;
            obj.save_to_file(reldev)
        end
        
        
        function save_to_file(obj, reldev)
            if obj.use_regions
               er_type = 'region';
            else
               er_type = 'normal';
            end
            if strcmp(obj.data_type, 'mnist')
                if strcmp(obj.loop_quantity, 'num_samples')
                    csvwrite(append('Results/Mnist/loopSamples/', er_type, '/', obj.kernel_type, '_reldev_nosc', '.txt'), reldev);
                elseif strcmp(obj.loop_quantity, 'graph_denisty')
                    csvwrite(append('Results/Mnist/loopDensity/', er_type, '/', obj.kernel_type, '_reldev_nosc', '.txt'), reldev);
                end
            elseif strcmp(obj.data_type, 'usps')
                if strcmp(obj.loop_quantity, 'num_samples')
                    csvwrite(append('Results/Usps/loopSamples/', er_type, '/', obj.kernel_type, '_reldev_nosc', '.txt'), reldev);

                elseif strcmp(obj.loop_quantity, 'graph_denisty')
                    csvwrite(append('Results/Usps/loopDensity/', er_type, '/', obj.kernel_type, '_reldev_nosc', '.txt'), reldev);
                end
            else
                if strcmp(obj.loop_quantity, 'num_samples')
                    csvwrite(append('Results/Uniform/loopSamples/', er_type, '/', obj.kernel_type, '_reldev_nosc', '.txt'), reldev);
                elseif strcmp(obj.loop_quantity, 'dimension')
                    csvwrite(append('Results/Uniform/loopDim/', er_type, '/', obj.kernel_type, '_reldev_nosc', '.txt'), reldev);
                end
            end
        end
    end
    
end