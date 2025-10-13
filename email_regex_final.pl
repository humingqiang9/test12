#!/usr/bin/perl
use strict;
use warnings;

my $text = "Please contact us at support\@example.com or sales\@shop.org for more information. Invalid: @.com, valid: user\@domain.co.uk";
# Регулярное выражение без \w, используя только [a-zA-Z0-9] и допустимые символы
my @emails = $text =~ /[a-zA-Z0-9][a-zA-Z0-9._-]*\@[a-zA-Z0-9][a-zA-Z0-9-]*(\.[a-zA-Z0-9][a-zA-Z0-9-]*)+/g;

print "Найденные email: @emails\n";