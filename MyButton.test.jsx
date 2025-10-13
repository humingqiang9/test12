import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import '@testing-library/jest-dom';
import MyButton from './MyButton';

describe('MyButton Component', () => {
  test('renders correctly with children', () => {
    render(<MyButton>Click Me</MyButton>);
    expect(screen.getByText(/click me/i)).toBeInTheDocument();
  });

  test('calls onClick handler when clicked', () => {
    const mockOnClick = jest.fn();
    render(<MyButton onClick={mockOnClick}>Click Me</MyButton>);
    fireEvent.click(screen.getByRole('button'));
    expect(mockOnClick).toHaveBeenCalledTimes(1);
  });

  test('is disabled when disabled prop is true', () => {
    render(<MyButton disabled>Click Me</MyButton>);
    const button = screen.getByRole('button');
    expect(button).toBeDisabled();
  });
});