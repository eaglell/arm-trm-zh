##### ​J1.2.582 SCTLR_ELx

##### J1.2.582 SCTLR_ELx

<div>

    // SCTLR_ELx - accessor
    // ====================
    accessor SCTLR_ELx() <=> value : SCTLRType
    begin
        getter
            return SCTLR_EL(S1TranslationRegime());
        end;
        setter
            SCTLR_EL(S1TranslationRegime()) = value;
        end;
    end;

</div>
