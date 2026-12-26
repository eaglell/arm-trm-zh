##### ​J1.4.404 BigEndian

##### J1.4.404 BigEndian

<div>

    // BigEndian()
    // ===========
    func BigEndian(acctype : AccessType) => boolean
    begin
        var bigend : boolean;
        if IsFeatureImplemented(FEAT_NV2) && acctype == AccessType_NV2 then
            return SCTLR_EL2().EE == ‘1’;
        end;
        if UsingAArch32() then
            bigend = (PSTATE.E != ‘0’);
        elsif PSTATE.EL == EL0 then
            bigend = (SCTLR_ELx().E0E != ‘0’);
        else
            bigend = (SCTLR_ELx().EE != ‘0’);
        end;
        return bigend;
    end;

</div>
