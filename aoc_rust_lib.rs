use pyo3::prelude::*;

macro_rules! days {
    ($($name:ident = $path:literal),* $(,)?) => {
        $(
            #[path = $path]
            mod $name;
        )*

        #[pymodule]
        fn aoc_rust(m: &Bound<'_, PyModule>) -> PyResult<()> {
            let py = m.py();
            let sys_modules = PyModule::import(py, "sys")?.getattr("modules")?;
            $(
                {
                    let d = PyModule::new(py, stringify!($name))?;
                    d.add_function(wrap_pyfunction!($name::part1, &d)?)?;
                    d.add_function(wrap_pyfunction!($name::part2, &d)?)?;
                    m.add_submodule(&d)?;
                    sys_modules.set_item(concat!("aoc_rust.", stringify!($name)), &d)?;
                }
            )*
            Ok(())
        }
    };
}

days! {
    y23d01 = "2023/1/solution.rs",
    y23d02 = "2023/2/solution.rs",
    y23d03 = "2023/3/solution.rs",
    y23d04 = "2023/4/solution.rs",
    y23d05 = "2023/5/solution.rs",
    y23d07 = "2023/7/solution.rs",
    y23d09 = "2023/9/solution.rs",
    y23d10 = "2023/10/solution.rs",
    y23d11 = "2023/11/solution.rs",
    y23d12 = "2023/12/solution.rs",
    y21d18 = "2021/18/solution.rs",
    y21d25 = "2021/25/solution.rs",
    y26d01 = "2026/1/solution.rs",
    y26d02 = "2026/2/solution.rs",
}