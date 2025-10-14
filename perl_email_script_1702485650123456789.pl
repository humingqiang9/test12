use strict;
use warnings;

# Sample text containing email addresses
my $text = "Please contact us at support\@example.com or sales\@company.org for more information. You can also reach admin\@test.net.";

# Regular expression to find email addresses
# [\w\.\-]+ matches the local part (before @)
# @ matches the literal @ symbol
# [\w\-]+ matches the domain name part
# (\.[\w\-]+)+ matches one or more domain extensions like .com, .org, .net.co.uk
my @emails = $text =~ /[\w\.\-]+@[\w\-]+(\.[\w\-]+)+/g;

# Print the found email addresses
print "Found emails: @emails\n";