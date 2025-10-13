#!/usr/bin/perl
use strict;
use warnings;

# Sample text containing email addresses
my $text = "Contact us at support\@example.com or sales\@company.org for more info. You can also reach admin\@test.net.";

# Regular expression to find email addresses
# [\w\.\-]+ : matches the username part (alphanumeric, dots, hyphens)
# @ : matches the literal @ symbol
# [\w\-]+ : matches the domain name part
# (\.[\w\-]+)+ : matches one or more domain extensions like .com, .co.uk
my @emails = $text =~ /[\w\.\-]+@[\w\-]+(\.[\w\-]+)+/g;

print "Found emails: \n";
foreach my $email (@emails) {
    print "- $email\n";
}

# Write the results to a file with a random name
my $filename = "emails_found_" . int(rand(10000)) . ".txt";
open(my $fh, '>', $filename) or die "Could not open file '$filename' $!";
foreach my $email (@emails) {
    print $fh "$email\n";
}
close $fh;

print "\nEmails saved to file: $filename\n";
