##### ​J1.4.809 DecodeGPTGranules

##### J1.4.809 DecodeGPTGranules

<div>

    // DecodeGPTGranules()
    // ===================
    // Decode a GPT Granules descriptor.
    func DecodeGPTGranules(pgs : PGSe, index : integer, gpt_entry : bits(64)) => GPTEntry
    begin
        var result : GPTEntry;
        result.gpi = gpt_entry[index*4 +:4];
        case pgs of
            when PGS_4KB  => result.size = GPTRange_4KB;
            when PGS_16KB => result.size = GPTRange_16KB;
            when PGS_64KB => result.size = GPTRange_64KB;
            otherwise     => unreachable;
        end;
        result.contig_size = result.size; // No contiguity
        result.level = 1;
        result.istable = FALSE;
        return result;
    end;

</div>
