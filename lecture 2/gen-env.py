from rix import rix

rix(
  date = "2025-08-04",
  r_pkgs = c("dplyr", "ggplot2"), # add languageserver if you plan to use VS Code
  py_conf = list(
    py_version = "3.13",
    py_pkgs = c("polars", "great-tables")
  ),
  ide = "none",
  project_path = ".",
  overwrite = TRUE
)