##### ​J1.2.340 CheckMemSetParams

##### J1.2.340 CheckMemSetParams

<div>

    // CheckMemSetParams()
    // ===================
    // Check if the parameters to a SET* or SETG* instruction are consistent with the
    // PE state and well-formed.
    func CheckMemSetParams(memset : SETParams, options : bits(2))
    begin
        let from_epilogue : boolean = memset.stage == MOPSStage_Epilogue;
        // Check if this version is consistent with the state of the call.
        if ((memset.stagesetsize != 0 || MemStageSetZeroSizeCheck()) &&
              (memset.setsize != 0 || MemSetZeroSizeCheck())) then
            let using_option_a : boolean = memset.nzcv[1] == ‘0’;
            if memset.implements_option_a != using_option_a then
                let formatoption : bits(2) = ‘1’:: (if memset.implements_option_a then ‘1’ else ‘0’);
                MismatchedMemSetException(memset, options, formatoption);
            end;
        end;
        // Check if the parameters to this instruction are valid.
        if memset.stage == MOPSStage_Main then
            if MemSetParametersIllformedM(memset) then
                let formatoption : bits(2) = ‘0’:: (if memset.implements_option_a then ‘1’ else ‘0’);
                MismatchedMemSetException(memset, options, formatoption);
            end;
        else
            let postsize : integer = SETPostSizeChoice(memset);
            if memset.setsize != postsize || MemSetParametersIllformedE(memset) then
                let formatoption : bits(2) = ‘0’:: (if memset.implements_option_a then ‘1’ else ‘0’);
                MismatchedMemSetException(memset, options, formatoption);
            end;
        end;
        return;
    end;

</div>
