##### ​J1.4.827 GPTLevel0EntryValid

##### J1.4.827 GPTLevel0EntryValid

<div>

    // GPTLevel0EntryValid()
    // =====================
    // Returns TRUE if the given level 0 gpt descriptor is valid, and FALSE otherwise.
    func GPTLevel0EntryValid(gpt_entry : bits(64)) => boolean
    begin
        case gpt_entry[3:0] of
            when GPT_Block => return GPTBlockDescriptorValid(gpt_entry);
            when GPT_Table => return GPTTableDescriptorValid(gpt_entry);
            otherwise      => return FALSE;
        end;
    end;

</div>
