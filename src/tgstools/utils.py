import multiprocessing
import pysam 

def get_readnames_from_file(filename):
    """
    Reads a list of read names from a file and returns them as a set for faster lookup.

    :param filename: Path to the file containing read names.
    :return: Set of read names.
    """
    with open(filename, "r") as f:
        return {line.strip() for line in f if line.strip()}  # Set comprehension for efficiency

def get_readnames_from_bamfile(bam_file):
    """
    Load all read names from a BAM file.
    
    :param bam_file: Path to the BAM file.
    :return: Set of read names.
    """
    read_names = set()
    
    # Open the BAM file using pysam
    with pysam.AlignmentFile(bam_file, "rb", threads = multiprocessing.cpu_count()) as bam:
        for read in bam:
            read_names.add(read.query_name)
    
    return read_names