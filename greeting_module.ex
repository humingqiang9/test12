defmodule GreetingModule do
  @doc "Возвращает приветствие для заданного имени."
  def greet(name) do
    "Привет, #{name}!"
  end
end