##### ​J1.2.194 AArch64_APAS

##### J1.2.194 AArch64_APAS

<div>

    // AArch64_APAS()
    // ==============
    // Decode Xt and perform an APAS operation for the decoded record.
    func AArch64_APAS(Xt : bits(64))
    begin
        var apas : APASRecord;
        let nse2 : bit = ‘0’;
        apas.paspace = DecodePASpace(nse2, Xt[62], Xt[63]);
        apas.pa = Xt[NUM_PABITS-1:6] :: ‘000000’;
        apas.target_attributes = Xt[2:0];
        if AArch64_LocationSupportsAPAS(apas) then
            APAS_OP(apas);
        end;
    end;

</div>
