##### ​J1.4.766 EffectiveE0HTRE

##### J1.4.766 EffectiveE0HTRE

<div>

    // EffectiveE0HTRE()
    // =================
    // Returns effective E0HTRE value
    func EffectiveE0HTRE() => bit
    begin
        return if ELUsingAArch32(EL2) then HTRFCR().E0HTRE else TRFCR_EL2().E0HTRE;
    end;

</div>
