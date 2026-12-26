##### ​J1.4.823 GPTContigDescriptorValid

##### J1.4.823 GPTContigDescriptorValid

<div>

    // GPTContigDescriptorValid()
    // ==========================
    // Returns TRUE if the given GPT Contiguous descriptor is valid, and FALSE otherwise.
    readonly func GPTContigDescriptorValid(level_1_entry : bits(64), pgs : PGSe) => boolean
    begin
        assert level_1_entry[3:0] == GPT_Contig;
        return (IsZero(level_1_entry[63:10]) &&
                !IsZero(level_1_entry[9:8])  &&
                GPIValid(level_1_entry[7:4]));
    end;

</div>
