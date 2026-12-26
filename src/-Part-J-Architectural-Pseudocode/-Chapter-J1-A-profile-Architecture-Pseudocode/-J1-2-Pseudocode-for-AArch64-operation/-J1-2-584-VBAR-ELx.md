##### ​J1.2.584 VBAR_ELx

##### J1.2.584 VBAR_ELx

<div>

    // VBAR_ELx - accessor
    // ===================
    accessor VBAR_ELx() <=> value : bits(64)
    begin
        getter
            return VBAR_EL(S1TranslationRegime());
        end;
        setter
            VBAR_EL(S1TranslationRegime())[63:0] = value;
        end;
    end;

</div>
