function [X, digit_to_idx, idx_to_digit] = preprocess_usps_data2(num_samples_per_digit)
    usps = load('Data/usps_all.mat');
    data = usps.data;
   [~, ~, num_digits] = size(data);
   X = [data(:, 1:num_samples_per_digit, 1)'; data(:, 1:num_samples_per_digit, 2)'; ...
       data(:, 1:num_samples_per_digit, 3)'; data(:, 1:num_samples_per_digit, 4)'; data(:, 1:num_samples_per_digit, 5)'; ...
       data(:, 1:num_samples_per_digit, 6)'; data(:, 1:num_samples_per_digit, 7)'; ...
       data(:, 1:num_samples_per_digit, 8)'; data(:, 1:num_samples_per_digit, 9)'];
   X = double(X);
   digit_to_idx = cell(1, num_digits-1);
   for i=1:(num_digits-1)
        digit_to_idx{i} = 1+(i-1)*num_samples_per_digit:num_samples_per_digit+(i-1)*num_samples_per_digit;
   end
   [n, ~] = size(X);
   idx_to_digit = zeros(n, 1);
   for i=1:(num_digits-1)
        idx_to_digit(digit_to_idx{i}) = i;
   end
end