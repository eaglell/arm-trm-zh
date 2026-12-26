##### ​J1.4.826 GPTL0Size

##### J1.4.826 GPTL0Size

<div>

    // GPTL0Size()
    // ===========
    // Returns number of bits covered by a level 0 GPT entry
    readonly func GPTL0Size() => AddressSize
    begin
        case GPCCR_EL3().L0GPTSZ of
            when ‘0000’ => return GPTRange_1GB;
            when ‘0100’ => return GPTRange_16GB;
            when ‘0110’ => return GPTRange_64GB;
            when ‘1001’ => return GPTRange_512GB;
            otherwise   => unreachable;
        end;
        return 30;
    end;

</div>
