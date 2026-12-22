// SPDX-License-Identifier: MIT
use std::{
    error::Error,
    ffi::{c_char, c_int, c_void, CStr, CString},
    os::unix::ffi::OsStrExt,
    path::Path,
};

const RTLD_NOW: c_int = 2;
#[cfg(target_os = "linux")]
const RTLD_LOCAL: c_int = 0;
#[cfg(target_os = "macos")]
const RTLD_LOCAL: c_int = 4;

#[cfg_attr(target_os = "linux", link(name = "dl"))]
extern "C" {
    fn dlopen(path: *const c_char, mode: c_int) -> *mut c_void;
    fn dlsym(handle: *mut c_void, name: *const c_char) -> *mut c_void;
    fn dlclose(handle: *mut c_void) -> c_int;
    fn dlerror() -> *const c_char;
}

pub struct Library(*mut c_void);

fn loader_error() -> String {
    // The loader owns this thread's diagnostic until the next loader call.
    let error = unsafe { dlerror() };
    if error.is_null() {
        return "no loader diagnostic".into();
    }
    unsafe { CStr::from_ptr(error) }.to_string_lossy().into_owned()
}

impl Library {
    pub fn load(path: &Path) -> Result<Self, Box<dyn Error>> {
        let path = CString::new(path.canonicalize()?.as_os_str().as_bytes())?;
        // Keep the NUL-terminated absolute path alive for dlopen.
        let handle = unsafe { dlopen(path.as_ptr(), RTLD_NOW | RTLD_LOCAL) };
        if handle.is_null() {
            return Err(format!("cannot load Score library: {}", loader_error()).into());
        }
        Ok(Self(handle))
    }

    pub fn symbol(&self, name: &CStr) -> Result<*mut c_void, Box<dyn Error>> {
        // Clear a prior error before looking up an export on the live handle.
        unsafe { dlerror() };
        let symbol = unsafe { dlsym(self.0, name.as_ptr()) };
        if symbol.is_null() {
            return Err(format!("missing Score export {}: {}",
                               name.to_string_lossy(), loader_error()).into());
        }
        Ok(symbol)
    }
}

impl Drop for Library {
    fn drop(&mut self) {
        // This instance owns one successful dlopen.
        unsafe { dlclose(self.0) };
    }
}
