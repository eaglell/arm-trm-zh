##### ​J1.3.197 AArch32_EncodePARSD

##### J1.3.197 AArch32_EncodePARSD

<div>

    // AArch32_EncodePARSD()
    // =====================
    // Returns 32-bit format PAR on address translation instruction.
    func AArch32_EncodePARSD(addrdesc_in : AddressDescriptor, supersection : bit, ss : SecurityState)
    begin
        PAR()[31:0] = Zeros{32};
        var addrdesc : AddressDescriptor = addrdesc_in;
        if !IsFault(addrdesc) then
            if (addrdesc.memattrs.memtype == MemType_Device ||
                    (addrdesc.memattrs.inner.attrs == MemAttr_NC &&
                     addrdesc.memattrs.outer.attrs == MemAttr_NC)) then
                addrdesc.memattrs.shareability = Shareability_OSH;
            end;
            var ns : bit;
            if ss == SS_NonSecure then
                ns = ARBITRARY : bit;
            elsif addrdesc.paddress.paspace == PAS_Secure then
                ns = ‘0’;
            else
                ns = ‘1’;
            end;
            let sh : bits(2) = ReportedPARShareability(PAREncodeShareability(addrdesc.memattrs));
            PAR().F      = ‘0’;
            PAR().SS     = supersection;
            PAR().Outer  = AArch32_ReportedOuterAttrs(AArch32_PAROuterAttrs(addrdesc.memattrs));
            PAR().Inner  = AArch32_ReportedInnerAttrs(AArch32_PARInnerAttrs(addrdesc.memattrs));
            PAR().F0_32.SH     = sh[1];
            PAR()[8]     = ImpDefBit(“Non-Faulting PAR”);               // IMPDEF
            PAR().NS     = ns;
            PAR().NOS    = sh[0];
            PAR().LPAE   = ‘0’;
            PAR().F0_32.PA     = addrdesc.paddress.address[31:12];
        else
            PAR().F      = ‘1’;
            PAR().FST    = AArch32_PARFaultStatusSD(addrdesc.fault);
            PAR().LPAE   = ‘0’;
            PAR()[31:16] = ImpDefBits{16}(“Faulting PAR”);              // IMPDEF
        end;
        return;
    end;

</div>
