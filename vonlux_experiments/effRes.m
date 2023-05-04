classdef effRes
   properties
       kernel_type %{mustBeText}
       kernel_param %{mustBeNumeric}
       kernel_func
       kernel
       L
       Lpinv
       use_regions
       degrees
       max_nn_dist
   end
   methods
        function obj = effRes(kernel_type, kernel_param, X, use_regions)
            if nargin > 0 
                obj.use_regions = use_regions;
                obj.kernel_type = kernel_type;
                obj.kernel_param = kernel_param;
                if strcmp(obj.kernel_type, 'gauss')
                    obj.kernel_func = @(X, kernel_param) kernels.gaussian_kernel(X, kernel_param);
                elseif strcmp(obj.kernel_type, 'knn')
                    obj.kernel_func = @(X, kernel_param) kernels.knn_kernel(kernels, X, kernel_param);
                elseif strcmp(obj.kernel_type, 'radial')
                    obj.kernel_func = @(X, kernel_param) kernels.radial_kernel(kernels, X, kernel_param);
                end

                obj = obj.calc_kernel(X);
                obj.L = obj.laplacian(obj.kernel);
                if obj.use_regions == false
                    obj.Lpinv = pinv(obj.L);
                end
            end
        end 
      
        function obj = calc_kernel(obj, X)
            if strcmp(obj.kernel_type, 'knn')
                [obj.kernel, obj.max_nn_dist] = obj.kernel_func(X, obj.kernel_param);
            else
                obj.kernel = obj.kernel_func(X, obj.kernel_param);
            end
            [n, ~] = size(X);
            obj.kernel = obj.kernel./n^2;
            obj.degrees = sum(obj.kernel, 2);
        end
        
        function d_node = get_degree(obj, indices_node)
            d_node = sum(obj.degrees(indices_node));
        end
   
       function rij = calc_er(obj, indices_source, indices_sink)
           if obj.use_regions
                indices = [indices_source, indices_sink];
                S = obj.schur_comp(obj.L, indices);
                [n, ~] = size(S);
                [~, m] = size(indices_source);
                ei = zeros(n, 1);
                ei(1:m) = 1;
                rij = 1/(transpose(ei)*S*ei);
           else
               rij = obj.calc_er_normal(indices_source, indices_sink);
           end
       end
       
       function Rij = calc_er_normal(obj, i, j)
            Rij = obj.Lpinv(i,i) + obj.Lpinv(j, j) - 2*obj.Lpinv(i,j);
        end

       function S = schur_comp(obj, M, indices)
            [~, n] = size(M);
            indices_comp = setdiff(1:n, indices);
            A = M(indices, indices);
            B = M(indices, indices_comp);
            C = M(indices_comp, indices);
            D = M(indices_comp, indices_comp);
            DC = D\C;
            S = A - B *  DC;
       end
     
       function L = laplacian(obj, W)
            D = sum(W, 2);
            L = diag(D) - W;
       end
       
   end
end