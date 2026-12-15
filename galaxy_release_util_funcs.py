"""مولّد تلقائياً — مكتبة galaxy_release_util لـ APL.

مكتبة galaxy_release_util للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية galaxy_release_util، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GALAXY_RELEASE_UTIL_FUNCS = {
    "جالاكسي_ريليس_وتيل_بوتستراب_هيستوري_وراب": "galaxy_release_util.bootstrap_history.wrap",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_إنشاء_تاج": "galaxy_release_util.point_release.create_tag",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_اقرأ_باكاج": "galaxy_release_util.point_release.read_package",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_اقرأ_ديكلاريد_فيرسيون": "galaxy_release_util.point_release.read_declared_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بارس_تشانجيلوج": "galaxy_release_util.point_release.parse_changelog",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_باكاج": "galaxy_release_util.point_release.Package",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_باكاج_أضف_ريليس": "galaxy_release_util.point_release.Package.add_release",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_باكاج_اكتب_هيستوري": "galaxy_release_util.point_release.Package.write_history",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_باكاج_جلب_كوميتس_سينك_آخر_فيرسيون": "galaxy_release_util.point_release.Package.get_commits_since_last_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بوش_ريفيرينسيس": "galaxy_release_util.point_release.push_references",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بول_ريكويست_سوماري": "galaxy_release_util.point_release.PullRequestSummary",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بومب_باكاج_فيرسيون": "galaxy_release_util.point_release.bump_package_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بويلد_باكاج": "galaxy_release_util.point_release.build_package",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بويلد_ميتا_ديبيندينسيس": "galaxy_release_util.point_release.build_meta_dependencies",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_تشانجيلوج_عنصر": "galaxy_release_util.point_release.ChangelogItem",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_تشيك_جالاكسي_ريبو_هل_كلين": "galaxy_release_util.point_release.check_galaxy_repo_is_clean",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_التالي_ديف_N_فيرسيون": "galaxy_release_util.point_release.get_next_devN_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_باكاج_هيستوري": "galaxy_release_util.point_release.get_package_history",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_برانتشيس": "galaxy_release_util.point_release.get_branches",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_روت_فيرسيون": "galaxy_release_util.point_release.get_root_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_كورينت_برانتش": "galaxy_release_util.point_release.get_current_branch",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_ماجور_مينور_فيرسيون_سترينجس": "galaxy_release_util.point_release.get_major_minor_version_strings",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جلب_مرتب_باكاج_باثس": "galaxy_release_util.point_release.get_sorted_package_paths",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_حدّث_باكاجيس": "galaxy_release_util.point_release.update_packages",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_حدّث_كلينت_فيرسيون": "galaxy_release_util.point_release.update_client_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_حمّل_باكاجيس": "galaxy_release_util.point_release.load_packages",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ريستور_فيرسيون_فيليس": "galaxy_release_util.point_release.restore_version_files",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ريليس_عنصر": "galaxy_release_util.point_release.ReleaseItem",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ستاج_تشانجيس_اند_كوميت": "galaxy_release_util.point_release.stage_changes_and_commit",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_شغّل_بويلد_باكاجيس": "galaxy_release_util.point_release.run_build_packages",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_شغّل_وبلود_باكاجيس": "galaxy_release_util.point_release.run_upload_packages",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_شو_موديفيد_باثس_اند_ديف": "galaxy_release_util.point_release.show_modified_paths_and_diff",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ضبط_روت_فيرسيون": "galaxy_release_util.point_release.set_root_version",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_كوميتس_إلى_برس": "galaxy_release_util.point_release.commits_to_prs",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_لابيل": "galaxy_release_util.point_release.Label",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ميرج_اند_ريسولف_برانتشيس": "galaxy_release_util.point_release.merge_and_resolve_branches",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ميرج_تشانجيس_ينتو_نيوير_برانتشيس": "galaxy_release_util.point_release.merge_changes_into_newer_branches",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_هل_جيت_كلين": "galaxy_release_util.point_release.is_git_clean",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_هل_ميرج_ريكويريد": "galaxy_release_util.point_release.is_merge_required",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_وبلود_باكاج": "galaxy_release_util.point_release.upload_package",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_وسير": "galaxy_release_util.point_release.User",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_وسير_كونفيرماتيون": "galaxy_release_util.point_release.user_confirmation",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ينسور_برانتشيس_وب_إلى_تاريخ": "galaxy_release_util.point_release.ensure_branches_up_to_date",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_ينسور_كلين_ميرجيس": "galaxy_release_util.point_release.ensure_clean_merges",
    "جالاكسي_ريليس_وتيل_جيثوب_كلينت_جيثوب_كلينت": "galaxy_release_util.github_client.github_client",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_حمّل_ريليس_إعداد": "galaxy_release_util.release_config.load_release_config",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_دوي_داتيس_حسب_فيرسيون": "galaxy_release_util.release_config.due_dates_by_version",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_ريسولف_فروم_ميليستونيس": "galaxy_release_util.release_config.resolve_from_milestones",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_ريليس_إعداد": "galaxy_release_util.release_config.ReleaseConfig",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_ريليس_إعداد_ريكوير": "galaxy_release_util.release_config.ReleaseConfig.require",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_ميليستون_دوي_داتيس": "galaxy_release_util.release_config.milestone_due_dates",
    "جالاكسي_ريليس_وتيل_كلي_خيارات_جمّع_خيارات": "galaxy_release_util.cli.options.group_options",
    "جالاكسي_ريليس_وتيل_كلي_خيارات_كليك_تاريخ": "galaxy_release_util.cli.options.ClickDate",
    "جالاكسي_ريليس_وتيل_كلي_خيارات_كليك_تاريخ_كونفيرت": "galaxy_release_util.cli.options.ClickDate.convert",
    "جالاكسي_ريليس_وتيل_كلي_خيارات_كليك_فيرسيون": "galaxy_release_util.cli.options.ClickVersion",
    "جالاكسي_ريليس_وتيل_كلي_خيارات_كليك_فيرسيون_كونفيرت": "galaxy_release_util.cli.options.ClickVersion.convert",
    "جالاكسي_ريليس_وتيل_ميتاداتا_بول_ريكويست_ليك": "galaxy_release_util.metadata.PullRequestLike",
    "جالاكسي_ريليس_وتيل_ميتاداتا_جلب_بروجيكت_ورل": "galaxy_release_util.metadata.get_project_url",
    "جالاكسي_ريليس_وتيل_ميتاداتا_جلب_ريبو_اسم": "galaxy_release_util.metadata.get_repo_name",
    "جالاكسي_ريليس_وتيل_ميتاداتا_ستريب_ريليس": "galaxy_release_util.metadata.strip_release",
    "جالاكسي_ريليس_وتيل_ميتاداتا_لابيل_ليك": "galaxy_release_util.metadata.LabelLike",
    "جالاكسي_ريليس_وتيل_وتيل_فيرسيون_فيليباث": "galaxy_release_util.util.version_filepath",
    "جالاكسي_ريليس_وتيل_وتيل_فيريفي_جالاكسي_روت": "galaxy_release_util.util.verify_galaxy_root",
    "جالاكسي_ريليس_وتيل_وتيل_يسكاب_رست_ينلين": "galaxy_release_util.util.escape_rst_inline",
}

GALAXY_RELEASE_UTIL_CONSTS = {
    "جالاكسي_ريليس_وتيل_بوتستراب_هيستوري_OLDER_ريليسيس_فيلينام": "galaxy_release_util.bootstrap_history.OLDER_RELEASES_FILENAME",
    "جالاكسي_ريليس_وتيل_بوتستراب_هيستوري_PRS_تيمبلات": "galaxy_release_util.bootstrap_history.PRS_TEMPLATE",
    "جالاكسي_ريليس_وتيل_بوتستراب_هيستوري_بروجيكت_NAME": "galaxy_release_util.bootstrap_history.PROJECT_NAME",
    "جالاكسي_ريليس_وتيل_بوتستراب_هيستوري_بروجيكت_OWNER": "galaxy_release_util.bootstrap_history.PROJECT_OWNER",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_FIRST_ريليس_تشانجيلوج_TEXT": "galaxy_release_util.point_release.FIRST_RELEASE_CHANGELOG_TEXT",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بروجيكت_NAME": "galaxy_release_util.point_release.PROJECT_NAME",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_بروجيكت_OWNER": "galaxy_release_util.point_release.PROJECT_OWNER",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_جرافقل_QUERY_وركيرس": "galaxy_release_util.point_release.GRAPHQL_QUERY_WORKERS",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_كوميت_PULL_ريكويستس_فراجمينت": "galaxy_release_util.point_release.COMMIT_PULL_REQUESTS_FRAGMENT",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_كوميتس_PER_جرافقل_QUERY": "galaxy_release_util.point_release.COMMITS_PER_GRAPHQL_QUERY",
    "جالاكسي_ريليس_وتيل_بوينت_ريليس_هيستوري_تيمبلات": "galaxy_release_util.point_release.HISTORY_TEMPLATE",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_بروجيكت_NAME": "galaxy_release_util.release_config.PROJECT_NAME",
    "جالاكسي_ريليس_وتيل_ريليس_إعداد_بروجيكت_OWNER": "galaxy_release_util.release_config.PROJECT_OWNER",
    "جالاكسي_ريليس_وتيل_ميتاداتا_بروجيكت_NAME": "galaxy_release_util.metadata.PROJECT_NAME",
    "جالاكسي_ريليس_وتيل_ميتاداتا_بروجيكت_OWNER": "galaxy_release_util.metadata.PROJECT_OWNER",
}

IMPORT_MODULES = ['galaxy_release_util', 'galaxy_release_util.bootstrap_history', 'galaxy_release_util.cli.options', 'galaxy_release_util.github_client', 'galaxy_release_util.metadata', 'galaxy_release_util.point_release', 'galaxy_release_util.release_config', 'galaxy_release_util.util']
IMPORT_CHECK = r"(?<![\w.])(?:galaxy_release_util)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GALAXY_RELEASE_UTIL_HELP = [
    "# galaxy_release_util - مكتبة galaxy_release_util للغة APL",
]

_GALAXY_RELEASE_UTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _galaxy_release_util_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GALAXY_RELEASE_UTIL_CONSTS:
        return GALAXY_RELEASE_UTIL_CONSTS[word]
    if word in GALAXY_RELEASE_UTIL_FUNCS:
        return GALAXY_RELEASE_UTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GALAXY_RELEASE_UTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GALAXY_RELEASE_UTIL_TOKEN.sub(_galaxy_release_util_replace, text)
