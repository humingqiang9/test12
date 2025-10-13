#!/usr/bin/perl
use strict;
use warnings;

my $text = "Please contact us at support\@example.com or sales\@shop.org for more information. Invalid: @.com, valid: user\@domain.co.uk";
# Корректное регулярное выражение: \\w для работы внутри []
my @emails = $text =~ /[a-zA-Z0-9][\\w\\.\\-]*\\@[\\w\\-]+(\\.[\\w\\-]+)+/g;

print "Найденные email: @emails\n";