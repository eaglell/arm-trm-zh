##### ​J1.3.238
AArch32_DecodeDescriptorTypeLD

##### J1.3.238 AArch32_DecodeDescriptorTypeLD

<div>

    // AArch32_DecodeDescriptorTypeLD()
    // ================================
    // Determine whether the long-descriptor is a page, block or table
    func AArch32_DecodeDescriptorTypeLD(descriptor : bits(64), level : integer) => DescriptorType
    begin
        if descriptor[1:0] == ‘11’ && level == FINAL_LEVEL then
            return DescriptorType_Leaf;
        elsif descriptor[1:0] == ‘11’ then
            return DescriptorType_Table;
        elsif descriptor[1:0] == ‘01’ && level != FINAL_LEVEL then
            return DescriptorType_Leaf;
        else
            return DescriptorType_Invalid;
        end;
    end;

</div>
