clear all;
close all;
clc;

color_darkgray = '#838B8B';
color_darkblue = '#00008B';
color_lightblue = '#3380f2';
color_black = '#5A5A5A';
color_pink = '#FFAEB9';
color_white =  '#FFFFFF';

lvl = 5;
omega = 12;
point_i = [0.2, 0.5];
point_j = [0.6, 0.5];
point_k = [0.8, 0.5];
[point_i, ~] = generate_swissroll3D(point_i, omega);
[point_j, ~] = generate_swissroll3D(point_j, omega);
[point_k, ~] = generate_swissroll3D(point_k, omega);

swissRollData=load(append('Data/swissRoll3D_lvl', num2str(lvl) ,'.mat'));
swissRoll = swissRollData.centers;

%swissRoll = swissRoll(sorting_indices, :);
%C = linspace(1, 0, length(swissRoll));
C = zeros(1, length(swissRoll));

%scatter3(swissRoll(:, 1), swissRoll(:, 2), swissRoll(:, 3), 2, C, ...
%    "MarkerEdgeColor", color_black, "MarkerFaceColor", color_darkgray)
fig=figure('Position', [10 10 700 400])
%fig=figure();
ax = axes;
scatter3(swissRoll(:, 1), swissRoll(:, 2), swissRoll(:, 3), 100, C)
hold on
scatter3(swissRoll(:, 1), 0.5*ones(1, length(swissRoll)), swissRoll(:, 3), 10, ...
    "MarkerEdgeColor", color_pink, "MarkerFaceColor", color_pink)
colormap(gray)

fig_i = scatter3(point_i(:, 1), point_i(:, 2), point_i(:, 3), 100, 'v', ...
        "MarkerEdgeColor", color_darkblue, "MarkerFaceColor", color_darkblue)
fig_j = scatter3(point_j(:, 1), point_j(:, 2), point_j(:, 3), 100, 'v', ...
        "MarkerEdgeColor", color_darkblue, "MarkerFaceColor", color_darkblue)
fig_k = scatter3(point_k(:, 1), point_k(:, 2), point_k(:, 3), 100, 'v', ...
        "MarkerEdgeColor", color_darkblue, "MarkerFaceColor", color_darkblue)

t(1) = text(point_i(:, 1)+0.05, point_i(:, 2), point_i(:, 3),  '(i)', 'Fontsize', 22);
t(2) = text(point_j(:, 1)+0.05, point_j(:, 2), point_j(:, 3), '(j)', 'Fontsize', 22);
t(3) = text(point_k(:, 1)+0.03, point_k(:, 2)-0.03, point_k(:, 3), '(k)', 'Fontsize', 22);

axHidden = axes('Visible','off','hittest','off'); % Invisible axes
linkprop([ax axHidden],{'CameraPosition' 'XLim' 'YLim' 'ZLim' 'Position'}); % The axes should stay aligned
set(fig_i,'Parent',axHidden); % Put the text in the invisible Axes
set(fig_j,'Parent',axHidden); % Put the text in the invisible Axes
set(fig_k,'Parent',axHidden); % Put the text in the invisible Axes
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

save_figure_path = append('Figures/', 'swissroll_epscov_3D_illustration')
%saveas(fig, save_figure_path)
saveas(gcf, strcat(save_figure_path, '.pdf'), 'pdf');
%saveas(gcf, strcat(save_figure_path, '.eps'), 'epsc');
saveas(gcf, strcat(save_figure_path, '.svg'), 'svg');


function [swissRoll, xcoord] = generate_swissroll3D(X, omega)
    swissRoll = [X(:, 1).*cos(omega.*X(:, 1)), X(:, 2), X(:, 1).*sin(omega.*X(:, 1))];
    xcoord = X;
end
