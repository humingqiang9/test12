#!/usr/bin/perl
use strict;
use warnings;

my $text = q{Please contact us at support@example.com or sales@shop.org for more information. Invalid: @.com, valid: user@domain.co.uk};
my @emails = $text =~ /[w.-]+@[w-]+(.[w-]+)+/g;

print "Найденные email: .com .org .uk\n";
