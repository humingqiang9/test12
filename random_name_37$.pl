#!/usr/bin/perl
use strict;
use warnings;

# A sample text containing email addresses
my $text = "Please reach out to john.doe\@test-domain.net or admin\@my-website.co.uk for assistance.";

# Regular expression to find email addresses
my @emails = $text =~ /[\w\.\-]+@[\w\.\-]+\.[a-zA-Z]{2,}/g;

# Print the found emails
if (@emails) {
    print "Found the following email addresses:\n";
    foreach my $email (@emails) {
        print "  - $email\n";
    }
} else {
    print "No email addresses found.\n";
}
