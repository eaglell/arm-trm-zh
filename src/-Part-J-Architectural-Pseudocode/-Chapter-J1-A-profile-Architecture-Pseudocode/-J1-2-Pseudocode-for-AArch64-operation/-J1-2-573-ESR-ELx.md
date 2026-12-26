##### ​J1.2.573 ESR_ELx

##### J1.2.573 ESR_ELx

<div>

    // ESR_ELx - accessor
    // ==================
    accessor ESR_ELx() <=> value : ESRType
    begin
        readonly getter
            return ESR_EL(S1TranslationRegime());
        end;
        setter
            ESR_EL(S1TranslationRegime()) = value;
        end;
    end;

</div>
