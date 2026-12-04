#!/usr/bin/env python

# purpose: to extract the alignment statistics for each line from the pipeline log
# usage: python3 extract-align-stats.py <ALIGN-LOG>

import sys
import re

log = open(sys.argv[1],'r')
started = False
stats = {}
cur_line = ""


for line in log:
    line = line.strip('\n')
    if line.startswith("Processing"):
        # if haven't started yet, change boolean
        if started == False:
            started = True
        else:
            pass
        # add to stats dictionary
        name = re.search("sample base name (.+)...", line)
        if name:
            stats[name.group(1)] = {"INPUT": "", "BOWTIE ZERO": "", "BOWTIE ONCE": "", "BOWTIE MULTIPLE": "", "OVERALL":"", "BEST UNIQUE":"", "BEST MULTI":""}
            cur_line = name.group(1)
        else:
            sys.exit("Could not identify sample base name for line " + line + ". Exiting...")
    else:
        # not a sample line and not started yet, do nothing with this line
        if started == False:
            pass
        # already started, process line
        else:
            # identify which line
            input_reads = re.search("^(.+) reads; of these:", line)
            bowtie_zero = re.search("\\((.+)%\\) aligned concordantly 0 times", line)
            bowtie_once = re.search("\\((.+)%\\) aligned concordantly exactly 1 time", line)
            bowtie_multiple = re.search("\\((.+)%\\) aligned concordantly >1 times", line)
            overall = re.search("^(.+)% overall alignment rate", line)
            best_unique = re.search("Found (.+) number of uniquely mapped reads", line)
            best_multi = re.search("Found (.+) number of multi-mapped reads", line)
            
            if input_reads:
                stats[cur_line]["INPUT"] = input_reads.group(1)
            
            elif bowtie_zero:
                stats[cur_line]["BOWTIE ZERO"] = bowtie_zero.group(1)

            elif bowtie_once:
                stats[cur_line]["BOWTIE ONCE"] = bowtie_once.group(1)

            elif bowtie_multiple:
                stats[cur_line]["BOWTIE MULTIPLE"] = bowtie_multiple.group(1)

            elif overall:
                stats[cur_line]["OVERALL"] = overall.group(1)

            elif best_unique:
                stats[cur_line]["BEST UNIQUE"] = best_unique.group(1)

            elif best_multi:
                stats[cur_line]["BEST MULTI"] = best_multi.group(1)

            # one of the irrelevant lines, just pass
            else:
                pass


print("Line", "Input Reads", "Aligned 0 Times (%)", "Aligned Exactly 1 Time (%)", "Aligned >1 Times (%)", "Overall Alignment Rate (%)", "# of Filtered Unique Reads", "# of Filtered Multi-Mapped Reads", sep='\t') 
for key,value in stats.items():
    print(key, stats[key]["INPUT"], stats[key]["BOWTIE ZERO"], stats[key]["BOWTIE ONCE"], stats[key]["BOWTIE MULTIPLE"], stats[key]["OVERALL"], stats[key]["BEST UNIQUE"], stats[key]["BEST MULTI"], sep='\t')

log.close()
