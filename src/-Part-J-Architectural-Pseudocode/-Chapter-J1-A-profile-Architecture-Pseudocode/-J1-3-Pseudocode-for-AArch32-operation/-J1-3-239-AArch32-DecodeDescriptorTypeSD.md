##### ​J1.3.239
AArch32_DecodeDescriptorTypeSD

##### J1.3.239 AArch32_DecodeDescriptorTypeSD

<div>

    // AArch32_DecodeDescriptorTypeSD()
    // ================================
    // Determine the type of the short-descriptor
    func AArch32_DecodeDescriptorTypeSD(descriptor : bits(32), level : integer) => SDFType
    begin
        if level == 1 && descriptor[1:0] == ‘01’ then
            return SDFType_Table;
        elsif level == 1 && descriptor[18, 1] == ‘01’ then
            return SDFType_Section;
        elsif level == 1 && descriptor[18, 1] == ‘11’ then
            return SDFType_Supersection;
        elsif level == 2 && descriptor[1:0] == ‘01’ then
            return SDFType_LargePage;
        elsif level == 2 && descriptor[1:0] == ‘1x’ then
            return SDFType_SmallPage;
        else
            return SDFType_Invalid;
        end;
    end;

</div>
