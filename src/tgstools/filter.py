import pysam
import multiprocessing

def filter_bam(input_bam, output_bam, read_names):
    """
    Filter the input BAM file and write only reads with names in the read_names list.
    
    :param input_bam: Path to the input BAM file
    :param output_bam: Path to the output BAM file
    :param read_names: List of read names to keep in the BAM file
    """
    with pysam.AlignmentFile(input_bam, "rb", threads = multiprocessing.cpu_count()) as samfile_in:
        with pysam.AlignmentFile(output_bam, "wb", header=samfile_in.header, threads = multiprocessing.cpu_count()) as samfile_out:
            for read in samfile_in:
                if read.query_name in read_names:
                    samfile_out.write(read)
