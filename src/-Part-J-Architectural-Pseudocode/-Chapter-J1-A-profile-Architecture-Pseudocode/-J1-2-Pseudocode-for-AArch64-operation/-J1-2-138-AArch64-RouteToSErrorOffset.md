##### ​J1.2.138
AArch64_RouteToSErrorOffset

##### J1.2.138 AArch64_RouteToSErrorOffset

<div>

    // AArch64_RouteToSErrorOffset()
    // =============================
    // Returns TRUE if synchronous External abort exceptions are taken to the
    // appropriate SError vector offset, and FALSE otherwise.
    func AArch64_RouteToSErrorOffset(target_el : bits(2)) => boolean
    begin
        if !IsFeatureImplemented(FEAT_DoubleFault) then return FALSE; end;
        var ease_bit : bit;
        case target_el of
            when EL3 =>
                ease_bit = SCR_EL3().EASE;
            when EL2 =>
                if IsFeatureImplemented(FEAT_DoubleFault2) && IsSCTLR2EL2Enabled() then
                    ease_bit = SCTLR2_EL2().EASE;
                else
                    ease_bit = ‘0’;
                end;
            when EL1 =>
                if IsFeatureImplemented(FEAT_DoubleFault2) && IsSCTLR2EL1Enabled() then
                    ease_bit = SCTLR2_EL1().EASE;
                else
                    ease_bit = ‘0’;
                end;
        end;
        return (ease_bit == ‘1’);
    end;

</div>
