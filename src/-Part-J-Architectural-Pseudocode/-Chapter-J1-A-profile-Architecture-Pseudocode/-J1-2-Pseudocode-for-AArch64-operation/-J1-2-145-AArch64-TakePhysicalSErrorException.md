##### ​J1.2.145
AArch64_TakePhysicalSErrorException

##### J1.2.145 AArch64_TakePhysicalSErrorException

<div>

    // AArch64_TakePhysicalSErrorException()
    // =====================================
    noreturn func AArch64_TakePhysicalSErrorException(implicit_esb : boolean)
    begin
        var masked : boolean;
        var target_el : bits(2);
        (masked, target_el) = PhysicalSErrorTarget();
        assert !masked;
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer    = 0x180;
        let fault : FaultRecord      = GetPendingPhysicalSError();
        var except : ExceptionRecord = ExceptionSyndrome(Exception_SError);
        let is_esb : boolean         = FALSE;
        let syndrome : bits(25)      = AArch64_PhysicalSErrorSyndrome(is_esb, implicit_esb);
        if IsSErrorEdgeTriggered() then
            ClearPendingPhysicalSError();
        end;
        if except.syndrome.iss[14] == ‘1’ then
            except.pavalid  = TRUE;
            except.paddress = fault.paddress;
        else
            except.pavalid  = FALSE;
            except.paddress = ARBITRARY : FullAddress;
        end;
        except.syndrome.iss = syndrome;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
