##### ​J1.3.229 AArch32_OutputDomain

##### J1.3.229 AArch32_OutputDomain

<div>

    // AArch32_OutputDomain()
    // ======================
    // Determine the domain the translated output address
    func AArch32_OutputDomain(regime : Regime, domain : bits(4)) => bits(2)
    begin
        var Dn : bits(2);
        if regime == Regime_EL30 then
            Dn = DACR_S()[((UInt(domain)) * 2) +: 2];
        elsif HaveEL(EL3) && ELUsingAArch32(EL3) then
            Dn = DACR_NS()[((UInt(domain)) * 2) +: 2];
        else
            Dn = DACR()[((UInt(domain)) * 2) +: 2];
        end;
        if Dn == ‘10’ then
            // Reserved value maps to an allocated value
            (-, Dn) = ConstrainUnpredictableBits{2}(Unpredictable_RESDACR);
        end;
        return Dn;
    end;

</div>
