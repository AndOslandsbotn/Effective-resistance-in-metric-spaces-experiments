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