##### ​J1.3.200 AArch32_PARInnerAttrs

##### J1.3.200 AArch32_PARInnerAttrs

<div>

    // AArch32_PARInnerAttrs()
    // =======================
    // Convert orthogonal attributes and hints to 32-bit PAR Inner field.
    func AArch32_PARInnerAttrs(memattrs : MemoryAttributes) => bits(3)
    begin
        var result : bits(3);
        if memattrs.memtype == MemType_Device then
            if memattrs.device == DeviceType_nGnRnE then
                result = ‘001’; // Non-cacheable
            elsif memattrs.device == DeviceType_nGnRE then
                result = ‘011’; // Non-cacheable
            end;
        else
            let inner : MemAttrHints = memattrs.inner;
            if inner.attrs == MemAttr_NC then
                result = ‘000’; // Non-cacheable
            elsif inner.attrs == MemAttr_WB && inner.hints[0] == ‘1’ then
                result = ‘101’; // Write-Back, Write-Allocate
            elsif inner.attrs == MemAttr_WT then
                result = ‘110’; // Write-Through
            elsif inner.attrs == MemAttr_WB && inner.hints[0] == ‘0’ then
                result = ‘111’; // Write-Back, no Write-Allocate
            end;
        end;
        return result;
    end;

</div>
