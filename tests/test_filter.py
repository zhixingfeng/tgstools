import pytest
import os
from tgstools.filter import filter_bam
from tgstools.utils import get_readnames_from_file
from tgstools.utils import get_readnames_from_bamfile


def test_filter_bam():
    bamfile = "tests/data/r10d053_5khz_hg002_chr10.head.1000.bam"
    readnamesfile = "tests/data/r10d053_5khz_hg002_chr10.head.1000.tail100.readid.txt"
    outfile = "tests/results/r10d053_5khz_hg002_chr10.head.1000.tail100.readid.bam"
    os.makedirs("tests/results", exist_ok = True)
    
    read_names = get_readnames_from_file(readnamesfile)
    filter_bam(bamfile, outfile, read_names)
    read_names_loaded = get_readnames_from_bamfile(outfile)

    assert read_names == read_names_loaded

    