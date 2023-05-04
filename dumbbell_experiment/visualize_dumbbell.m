clear all;
close all;
clc;

color_darkgray = '#838B8B';
color_darkblue = '#00008B';
color_lightblue = '#3380f2';
color_black = '#5A5A5A';
color_pink = '#FFAEB9';

dsphere = 3;
dplane = 1;
epsilon_cover = false;
if epsilon_cover
    epsilon_cover_txt = 'True';
else
    epsilon_cover_txt = 'False';
end

if epsilon_cover
    lvl = 10;
    dumbbellData=load(append('Data/dumbbell_Dsphere', num2str(dsphere), ...
            '_Dplane', num2str(dplane), '_lvl', num2str(lvl), '.mat'));
    dumbbell = dumbbellData.centers;
else
    dumbbellData=load(append('Data/dumbbell_Dsphere', num2str(dsphere), ...
            '_Dplane', num2str(dplane), '_small_for_viz', '.mat'));
    dumbbell = dumbbellData.dumbbell;
end

point_i = [0.9, 0, 0];
point_j = [-0.4, -0.4, -0.4];
dist_ij = norm(point_i-point_j, 2);
point_k = zeros(1, 3);
point_k(1) = point_i(1) + dist_ij;


fig=figure('Position', [10 10 1000 400])
ax = axes;
scatter3(dumbbell(:, 1), dumbbell(:, 2), dumbbell(:, 3), 4, ...
     "MarkerEdgeColor", color_black, "MarkerFaceColor", color_darkgray);
hold on
scatter3(point_i(:, 1), point_i(:, 2), point_i(:, 3), 100, 'v', ...
     "MarkerEdgeColor", color_black, "MarkerFaceColor", color_pink);
scatter3(point_j(:, 1), point_j(:, 2), point_j(:, 3), 100, 'v', ...
     "MarkerEdgeColor", color_black, "MarkerFaceColor", color_pink);
scatter3(point_k(:, 1), point_k(:, 2), point_k(:, 3), 100, 'v', ...
     "MarkerEdgeColor", color_black, "MarkerFaceColor", color_pink);
 
t(1) = text(point_i(:, 1)+0.12, point_i(:, 2)+0.12, '(i)', 'Fontsize', 22);
t(2) = text(point_j(:, 1)-0.12, point_j(:, 2)-0.42, '(j)', 'Fontsize', 22);
t(3) = text(point_k(:, 1)+0.12, point_k(:, 2)+0.12, '(k)', 'Fontsize', 22);

axHidden = axes('Visible','off','hittest','off'); % Invisible axes
linkprop([ax axHidden],{'CameraPosition' 'XLim' 'YLim' 'ZLim' 'Position'}); % The axes should stay aligned
set(t,'Parent',axHidden); % Put the text in the invisible Axes

ax = gca;
ax.FontSize = 16; 
xlabel('x-axis', 'FontSize', 22);
ylabel('y-axis', 'FontSize', 22);

yh = get(gca,'YLabel'); % Handle of the z label
set(yh, 'Units', 'Normalized')
pos = get(yh, 'Position');
set(yh, 'Position',pos.*[0.3,0.5,0],'Rotation',-50)
view(-10, 35)

save_figure_path = append('Figures/', 'dumbbell_illustration_epscov', epsilon_cover_txt)
%saveas(fig, save_figure_path)
%saveas(gcf, strcat(save_figure_path, '.pdf'), 'pdf');
%saveas(gcf, strcat(save_figure_path, '.eps'), 'epsc');
saveas(gcf, strcat(save_figure_path, '.svg'), 'svg');



