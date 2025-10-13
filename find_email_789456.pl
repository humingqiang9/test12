#!/usr/bin/perl
use strict;
use warnings;

# Sample text containing an email
my $text = "Please contact us at support\@example.com for more information.";

# Regular expression to match an email address
my $email_regex = qr/\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b/;

# Find the email
if ($text =~ /($email_regex)/) {
    print "Found email: $1\n";
} else {
    print "No email found.\n";
}