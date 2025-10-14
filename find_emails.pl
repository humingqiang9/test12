#!/usr/bin/perl
use strict;
use warnings;

# Sample text containing email addresses
my $text = "Please contact us at support\@example.com or sales\@company.org for more information. You can also reach john.doe+newsletter\@sub.domain.co.uk.";

# Regular expression to find email addresses
# This is a basic regex and might not cover all edge cases of RFC 5322
my @emails = $text =~ /[\w\.\-]+\@[\w\.\-]+\.\w+/g;

print "Found the following email addresses:\n";
foreach my $email (@emails) {
    print "  - $email\n";
}
