#!/usr/bin/perl
use strict;
use warnings;

my $text = "Please contact us at support\@example.com or sales\@shop.org for more information. Invalid: @.com, valid: user\@domain.co.uk";
# Регулярное выражение без группировки для захвата, только для поиска
# Используем m//g в списочном контексте для захвата всего совпадения
my @emails = $text =~ /[a-zA-Z0-9][a-zA-Z0-9._-]*\@[a-zA-Z0-9][a-zA-Z0-9-]*\.(?:[a-zA-Z0-9][a-zA-Z0-9-]*\.)*[a-zA-Z]{2,}/g;

print "Найденные email: @emails\n";