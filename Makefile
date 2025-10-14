# Define the compiler
CXX = g++

# Define any compiler flags
CXXFLAGS = -Wall -Wextra -std=c++17

# Define the name of the executable
TARGET = my_program

# Define the source files
SOURCES = main.cpp utils.cpp

# Define the object files
OBJECTS = $(SOURCES:.cpp=.o)

# Define the test executable name
TEST_TARGET = test_runner

# Define test source files
TEST_SOURCES = test_main.cpp test_utils.cpp
TEST_OBJECTS = $(TEST_SOURCES:.cpp=.o)

# Default target
all: $(TARGET)

# Build the main executable
$(TARGET): $(OBJECTS)
	$(CXX) $(CXXFLAGS) -o $(TARGET) $(OBJECTS)

# Compile source files into object files
%.o: %.cpp
	$(CXX) $(CXXFLAGS) -c $< -o $@

# Build the test executable
test_build: $(TEST_OBJECTS) $(OBJECTS)
	$(CXX) $(CXXFLAGS) -o $(TEST_TARGET) $(TEST_OBJECTS) $(OBJECTS)

# Run tests (requires test executable to be built)
test: test_build
	./$(TEST_TARGET)

# Clean up generated files
clean:
	rm -f $(OBJECTS) $(TEST_OBJECTS) $(TARGET) $(TEST_TARGET)

# Declare phony targets
.PHONY: all test_build test clean