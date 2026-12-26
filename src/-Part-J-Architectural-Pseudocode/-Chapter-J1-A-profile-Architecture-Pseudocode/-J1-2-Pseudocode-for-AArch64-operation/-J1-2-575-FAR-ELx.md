##### ​J1.2.575 FAR_ELx

##### J1.2.575 FAR_ELx

<div>

    // FAR_ELx - accessor
    // ==================
    accessor FAR_ELx() <=> value : bits(64)
    begin
        readonly getter
            return FAR_EL(S1TranslationRegime());
        end;
        setter
            FAR_EL(S1TranslationRegime()) = value;
        end;
    end;

</div>
