clear all;
close all;
clc;

color_darkgray = '#838B8B';
color_darkblue = '#00008B';
color_lightblue = '#3380f2';
color_black = '#5A5A5A';
color_pink = '#FFAEB9';
color_white =  '#FFFFFF';

omega = 12;
point1 = [0.2, 0.2];
point2 = [0.4, 0.4];
point3 = [0.6, 0.6];
point4 = [0.7, 0.7];
point5 = [0.8, 0.8];
point6 = [0.9, 0.9];
points = [point1; point2; point3; point4; point5; point6];

% Generate line intersecting the points
x_coord_line = linspace(0, 1, 1000);
y_coord_line = x_coord_line;
line = [x_coord_line; y_coord_line]';
[line, ~] = generate_swissroll3D(line, omega);

points_new = zeros(length(points), 3);
for idx=1:length(points)
    [points_new(idx, :), ~] = generate_swissroll3D(points(idx, :), omega);
end
points = points_new;

swissRollData=load(append('Data/swiss_roll_data.mat'));
swissRoll = swissRollData.swissRoll;
xcoord = swissRollData.xcoord;
[out,idx] = sort(xcoord);
swissRoll = swissRoll(idx, :);
C = linspace(1, 0, length(swissRoll));


%scatter3(swissRoll(:, 1), swissRoll(:, 2), swissRoll(:, 3), 2, C, ...
%    "MarkerEdgeColor", color_black, "MarkerFaceColor", color_darkgray)
fig=figure('Position', [10 10 700 400])
%fig=figure();
ax = axes;
scatter3(swissRoll(:, 1), swissRoll(:, 2), swissRoll(:, 3), 2, C)
hold on
scatter3(line(:, 1), line(:, 2), line(:, 3), 10, ...
    "MarkerEdgeColor", color_pink, "MarkerFaceColor", color_pink)
colormap(gray)

figure_collection = cell(length(points), 1);
for idx=1:length(points)
    figure_collection{idx} = scatter3(points(:, 1), points(:, 2), points(:, 3), 100, 'v', ...
            "MarkerEdgeColor", color_darkblue, "MarkerFaceColor", color_darkblue)
end

for idx=1:length(points)
    if idx==6
        t(idx) = text(points(idx, 1)+0.05, points(idx, 2), points(idx, 3)+0.1, append('(', num2str(idx) ,')'), 'Fontsize', 22);
    else
        t(idx) = text(points(idx, 1)+0.05, points(idx, 2), points(idx, 3), append('(', num2str(idx) ,')'), 'Fontsize', 22);
    end
end

axHidden = axes('Visible','off','hittest','off'); % Invisible axes
linkprop([ax axHidden],{'CameraPosition' 'XLim' 'YLim' 'ZLim' 'Position'}); % The axes should stay aligned
for idx=1:length(points)
    set(figure_collection{idx},'Parent',axHidden); % Put the text in the invisible Axes
end
set(t,'Parent',axHidden); % Put the text in the invisible Axes

ax = gca;
ax.FontSize = 16; 
xlabel('x-axis', 'FontSize', 22);
ylabel('y-axis', 'FontSize', 22);

yh = get(gca,'YLabel'); % Handle of the z label
set(yh, 'Units', 'Normalized')
pos = get(yh, 'Position');
set(yh, 'Position',pos.*[-1, -8,0.7],'Rotation',90)
view(10, 5)

save_figure_path = append('Figures/', 'swiss_roll_3D_illustration')
%saveas(fig, save_figure_path)
saveas(gcf, strcat(save_figure_path, '.svg'), 'svg');
%saveas(gcf, strcat(save_figure_path, '.pdf'), 'pdf');
%saveas(gcf, strcat(save_figure_path, '.eps'), 'epsc');



function [swissRoll, xcoord] = generate_swissroll3D(X, omega)
    swissRoll = [X(:, 1).*cos(omega.*X(:, 1)), X(:, 2), X(:, 1).*sin(omega.*X(:, 1))];
    xcoord = X;
end
