from .markdown_emails import send_markdown_email


def send_email(
    subject,
    recipient_list,
    *,
    markdown_template,
    context=None,
):
    """
    Send an email using a Markdown template.

    This function standardizes all outbound emails to use Markdown-based
    templates for consistency, flexibility, and maintainability.

    Parameters
    ----------
    subject : str
        The subject line of the email.

    recipient_list : list[str]
        A list of recipient email addresses.

    markdown_template : str
        Path to the Markdown template file (required).

    context : dict, optional
        Dictionary of variables used to render the template.

    Returns
    -------
    Any
        The result returned by `send_markdown_email`.
    """
    return send_markdown_email(
        subject=subject,
        recipient_list=recipient_list,
        markdown_template=markdown_template,
        context=context,
    )