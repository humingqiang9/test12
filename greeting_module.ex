defmodule GreetingModule do
  @doc """
  Возвращает строку приветствия.
  """
  def greet(name) do
    "Hello, #{name}!"
  end
end