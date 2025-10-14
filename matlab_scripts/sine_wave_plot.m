% This MATLAB script plots a sine wave.
% It generates the wave over one full period (0 to 2*pi) and displays it.

% Define the x-axis values (from 0 to 2*pi)
x = linspace(0, 2*pi, 1000);

% Calculate the corresponding y-axis values (sine of x)
y = sin(x);

% Create the plot
figure;
plot(x, y, 'b-', 'LineWidth', 2);

% Add labels and title
xlabel('x (radians)');
ylabel('sin(x)');
title('Plot of a Sine Wave');

% Add a grid for better readability
grid on;

% Optional: Save the figure as an image
% Uncomment the next line if you want to save the plot.
% saveas(gcf, 'sine_wave.png');