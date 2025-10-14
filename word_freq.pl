#!/usr/bin/perl
use strict;
use warnings;

my %word_count;

# Check if filename is provided
if (@ARGV != 1) {
    print "Usage: $0 <filename>\n";
    exit 1;
}

my $filename = $ARGV[0];

# Open the file
open(my $fh, '<', $filename) or die "Could not open file '$filename': $!";

# Read the file line by line
while (my $line = <$fh>) {
    # Convert to lowercase and split into words
    foreach my $word (split /\W+/, lc $line) {
        # Skip empty strings
        if ($word) {
            $word_count{$word}++;
        }
    }
}

close($fh);

# Print the word frequencies
foreach my $word (sort keys %word_count) {
    print "$word: $word_count{$word}\n";
}