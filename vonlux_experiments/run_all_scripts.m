close all;
clear all;
clc;


% %% Run sample experiments
% fprintf('Sample experiment usps, no region \n')
% tic
% data_type = 'usps';
% use_regions = false;
% num_samples = [100, 333, 555, 777, 1000];
% run_samples_experiments(data_type, use_regions, num_samples)
% toc
% 
% fprintf('Sample experiment usps, region \n')
% tic
% data_type = 'usps';
% use_regions = true;
% num_samples = [100, 333, 555, 777, 1000]; 
% run_samples_experiments(data_type, use_regions, num_samples)
% toc
% 
fprintf('Sample experiment uniform, no region \n')
tic
data_type = 'uniform';
use_regions = false;
num_samples = [500, 1000, 2000, 4000, 6000, 8000, 10000]; %, 10000];
run_samples_experiments(data_type, use_regions, num_samples);
toc

fprintf('Sample experiment uniform, region \n')
tic
data_type = 'uniform';
use_regions = true;
num_samples = [500, 1000, 2000, 4000, 6000, 8000, 10000]; %, 5000, 7000, 9000]; %, 10000];
run_samples_experiments(data_type, use_regions, num_samples);
toc

% %% Run loop dimension experiments
% fprintf('Dimension experiment uniform, no region \n')
% tic
% data_type = 'uniform';
% use_regions = false;
% dimension_grid = [2, 4, 6, 8, 10];
% run_dimension_experiments(data_type, use_regions, dimension_grid)
% toc
% 
% fprintf('Dimension experiment uniform, region \n')
% tic
% data_type = 'uniform';
% use_regions = true;
% dimension_grid = [2, 4, 6, 8, 10];
% run_dimension_experiments(data_type, use_regions, dimension_grid)
% toc

% 
% %% Run density experiment for usps data
% fprintf('Density experiment, no region \n')
% tic
% data_type = 'usps';
% use_regions = false;
% run_density_experiment(data_type, use_regions);
% toc
% 
% fprintf('Density experiment, region \n')
% tic
% data_type = 'usps';
% use_regions = true;
% run_density_experiment(data_type, use_regions);
% toc

