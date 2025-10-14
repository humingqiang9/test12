my %word_count;
open my $fh, "<", $ARGV[0] or die "Cannot open file: $!";
while (my $line = <$fh>) {
    chomp $line;
    $line = lc($line);
    $line =~ s/[^\w\s]//g;
    my @words = split /\s+/, $line;
    for my $word (@words) {
        $word_count{$word}++;
    }
}
close $fh;
for my $word (sort keys %word_count) {
    print "$word: $word_count{$word}\n";
}
