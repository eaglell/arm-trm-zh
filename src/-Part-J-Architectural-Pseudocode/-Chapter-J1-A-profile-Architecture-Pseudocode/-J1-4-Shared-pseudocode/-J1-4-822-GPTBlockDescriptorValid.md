##### ​J1.4.822 GPTBlockDescriptorValid

##### J1.4.822 GPTBlockDescriptorValid

<div>

    // GPTBlockDescriptorValid()
    // =========================
    // Returns TRUE if the given GPT Block descriptor is valid, and FALSE otherwise.
    func GPTBlockDescriptorValid(level_0_entry : bits(64)) => boolean
    begin
        assert level_0_entry[3:0] == GPT_Block;
        return IsZero(level_0_entry[63:8]) && GPIValid(level_0_entry[7:4]);
    end;

</div>
