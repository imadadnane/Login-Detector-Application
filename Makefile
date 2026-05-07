# MALICIOUS LOGIN DETECTOR
# Makefile

CC = gcc
CFLAGS = -Wall -Wextra -g
SRCDIR = src
OBJDIR = obj
BINDIR = bin
INCDIR = include

# Source files
SOURCES = $(SRCDIR)/main.c \
          $(SRCDIR)/module1_storage.c \
          $(SRCDIR)/module2_stack.c \
          $(SRCDIR)/module3_queue.c \
          $(SRCDIR)/module4_search.c \
          $(SRCDIR)/module5_sorting.c \
          $(SRCDIR)/module6_tree.c \
          $(SRCDIR)/module7_graph.c \
          $(SRCDIR)/data_loader.c \
          $(SRCDIR)/utils.c

# Object files
OBJECTS = $(OBJDIR)/main.o \
          $(OBJDIR)/module1_storage.o \
          $(OBJDIR)/module2_stack.o \
          $(OBJDIR)/module3_queue.o \
          $(OBJDIR)/module4_search.o \
          $(OBJDIR)/module5_sorting.o \
          $(OBJDIR)/module6_tree.o \
          $(OBJDIR)/module7_graph.o \
          $(OBJDIR)/data_loader.o \
          $(OBJDIR)/utils.o

# Executable name
TARGET = $(BINDIR)/login_detector

# Default target
all: directories $(TARGET)

# Create directories if they don't exist
directories:
	mkdir -p $(OBJDIR) $(BINDIR)

# Link object files
$(TARGET): $(OBJECTS)
	$(CC) $(OBJECTS) -o $(TARGET)

# Compile source files to object files
$(OBJDIR)/main.o: $(SRCDIR)/main.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module1_storage.o: $(SRCDIR)/module1_storage.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module2_stack.o: $(SRCDIR)/module2_stack.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module3_queue.o: $(SRCDIR)/module3_queue.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module4_search.o: $(SRCDIR)/module4_search.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module5_sorting.o: $(SRCDIR)/module5_sorting.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module6_tree.o: $(SRCDIR)/module6_tree.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/module7_graph.o: $(SRCDIR)/module7_graph.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/data_loader.o: $(SRCDIR)/data_loader.c
	$(CC) $(CFLAGS) -c $< -o $@

$(OBJDIR)/utils.o: $(SRCDIR)/utils.c
	$(CC) $(CFLAGS) -c $< -o $@

# Clean up
clean:
	rm -rf $(OBJDIR)/*.o $(TARGET)

# Run the program
run: all
	cd $(BINDIR) && ./login_detector

.PHONY: all clean run directories
