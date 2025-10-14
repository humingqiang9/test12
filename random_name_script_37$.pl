#!/usr/bin/perl
use strict;
use warnings;

# This script finds email addresses in a given text using a regular expression.

my $sample_text = "Contact us at support\@example.com or sales\@company.org for more info. You can also reach john.doe+newsletter\@sub.domain.co.uk.";

# Regular expression to match email addresses.
# It looks for:
# - One or more word characters, dots, or hyphens ([\w\.\-]+)
# - An '@' symbol
# - One or more word characters, dots, or hyphens ([\w\.\-]+)
# - A literal dot (\.)
# - One or more word characters (\w+)
my @found_emails = $sample_text =~ /[\w\.\-]+\@[\w\.\-]+\.\w+/g;

print "Found the following email addresses:\n";
foreach my $email (@found_emails) {
    print " - $email\n";
}
