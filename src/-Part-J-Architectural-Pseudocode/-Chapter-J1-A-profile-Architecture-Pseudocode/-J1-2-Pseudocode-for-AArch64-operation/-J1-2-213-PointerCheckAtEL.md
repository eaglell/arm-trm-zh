##### ​J1.2.213 PointerCheckAtEL

##### J1.2.213 PointerCheckAtEL

<div>

    // PointerCheckAtEL()
    // ==================
    // Apply Checked Pointer Arithmetic at the specified EL.
    func PointerCheckAtEL(el : bits(2), result : bits(64), base : bits(64),
                          cptm_detected : boolean) => bits(64)
    begin
        var rv : bits(64)  = result;
        let previous_detection : boolean = (base[55] != base[54]);
        let cpta_detected : boolean = (result[63:56] != base[63:56] || previous_detection);
        if ((cpta_detected && EffectiveCPTA(el) == ‘1’) ||
              (cptm_detected && EffectiveCPTM(el) == ‘1’)) then
            rv[63:55] = base[63:55];
            rv[54] = NOT(rv[55]);
        end;
        return rv;
    end;

</div>
