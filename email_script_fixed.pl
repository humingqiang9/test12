#!/usr/bin/perl
use strict;
use warnings;

my $text = "Please contact us at support\@example.com or sales\@shop.org for more information. Invalid: @.com, valid: user\@domain.co.uk";
# Правильное регулярное выражение для поиска email
my @emails = $text =~ /[\w\.\-]+\@[\w\-]+(\.[\w\-]+)+/g;

print "Найденные email: @emails\n";