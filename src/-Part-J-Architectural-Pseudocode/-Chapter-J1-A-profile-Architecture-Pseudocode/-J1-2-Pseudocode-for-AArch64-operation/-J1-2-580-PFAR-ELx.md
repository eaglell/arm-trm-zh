##### ​J1.2.580 PFAR_ELx

##### J1.2.580 PFAR_ELx

<div>

    // PFAR_ELx - accessor
    // ===================
    accessor PFAR_ELx() <=> value : bits(64)
    begin
        getter
            return PFAR_EL(S1TranslationRegime());
        end;
        setter
            PFAR_EL(S1TranslationRegime()) = value;
        end;
    end;

</div>
