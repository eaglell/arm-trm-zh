##### ​J1.3.196 AArch32_EncodePARLD

##### J1.3.196 AArch32_EncodePARLD

<div>

    // AArch32_EncodePARLD()
    // =====================
    // Returns 64-bit format PAR on address translation instruction.
    func AArch32_EncodePARLD(addrdesc : AddressDescriptor, ss : SecurityState)
    begin
        PAR()[63:0] = Zeros{64};
        if !IsFault(addrdesc) then
            var ns : bit;
            if ss == SS_NonSecure then
                ns = ARBITRARY : bit;
            elsif addrdesc.paddress.paspace == PAS_Secure then
                ns = ‘0’;
            else
                ns = ‘1’;
            end;
            PAR().F      = ‘0’;
            PAR().F0_64.SH     = ReportedPARShareability(PAREncodeShareability(addrdesc.memattrs));
            PAR().NS     = ns;
            PAR()[10]    = ImpDefBit(“Non-Faulting PAR”);               // IMPDEF
            PAR().LPAE   = ‘1’;
            PAR().F0_64.PA     = addrdesc.paddress.address[39:12];
            PAR().ATTR   = ReportedPARAttrs(EncodePARAttrs(addrdesc.memattrs));
        else
            PAR().F      = ‘1’;
            PAR().FST    = AArch32_PARFaultStatusLD(addrdesc.fault);
            PAR().S2WLK  = if addrdesc.fault.s2fs1walk then ‘1’ else ‘0’;
            PAR().FSTAGE = if addrdesc.fault.secondstage then ‘1’ else ‘0’;
            PAR().LPAE   = ‘1’;
            PAR()[63:48] = ImpDefBits{16}(“Faulting PAR”);             // IMPDEF
        end;
        return;
    end;

</div>
